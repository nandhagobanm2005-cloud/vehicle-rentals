import sqlite3
import json
from datetime import date
from typing import List, Optional
from pathlib import Path

DB_PATH = Path("rental_data.db")


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create tables if they don't exist."""
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS vehicles (
            vehicle_id   TEXT PRIMARY KEY,
            type         TEXT NOT NULL,
            brand        TEXT NOT NULL,
            model        TEXT NOT NULL,
            year         INTEGER,
            color        TEXT,
            rate_per_day REAL NOT NULL,
            is_available INTEGER NOT NULL DEFAULT 1,
            extra_data   TEXT   -- JSON for type-specific fields
        );

        CREATE TABLE IF NOT EXISTS bookings (
            booking_id         TEXT PRIMARY KEY,
            customer_name      TEXT NOT NULL,
            customer_phone     TEXT,
            vehicle_id         TEXT NOT NULL,
            start_date         TEXT NOT NULL,
            end_date           TEXT NOT NULL,
            returned           INTEGER NOT NULL DEFAULT 0,
            actual_return_date TEXT,
            FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id)
        );
        """)


# ── Vehicle persistence ────────────────────────────────────────────────────────

def save_vehicle(v) -> None:
    from models.vehicle import Car, Bike
    extra = {}
    if isinstance(v, Car):
        extra = {"seat_count": v.seat_count, "fuel_type": v.fuel_type,
                 "has_ac": v.has_ac, "ac_surcharge_per_day": v.ac_surcharge_per_day}
    elif isinstance(v, Bike):
        extra = {"engine_cc": v.engine_cc, "bike_type": v.bike_type,
                 "weekly_discount_pct": v.weekly_discount_pct}

    with get_conn() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO vehicles
            (vehicle_id, type, brand, model, year, color, rate_per_day, is_available, extra_data)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (v.vehicle_id, v.vehicle_type(), v.brand, v.model, v.year,
              v.color, v.rate_per_day, int(v.is_available), json.dumps(extra)))


def update_vehicle_availability(vehicle_id: str, is_available: bool) -> None:
    with get_conn() as conn:
        conn.execute("UPDATE vehicles SET is_available=? WHERE vehicle_id=?",
                     (int(is_available), vehicle_id))


def load_all_vehicles() -> list:
    from models.vehicle import Car, Bike
    vehicles = []
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM vehicles").fetchall()
    for row in rows:
        extra = json.loads(row["extra_data"] or "{}")
        if row["type"] == "Car":
            v = Car(
                vehicle_id=row["vehicle_id"], brand=row["brand"], model=row["model"],
                rate_per_day=row["rate_per_day"], is_available=bool(row["is_available"]),
                year=row["year"], color=row["color"],
                seat_count=extra.get("seat_count", 5),
                fuel_type=extra.get("fuel_type", "Petrol"),
                has_ac=extra.get("has_ac", True),
                ac_surcharge_per_day=extra.get("ac_surcharge_per_day", 200.0),
            )
        else:
            v = Bike(
                vehicle_id=row["vehicle_id"], brand=row["brand"], model=row["model"],
                rate_per_day=row["rate_per_day"], is_available=bool(row["is_available"]),
                year=row["year"], color=row["color"],
                engine_cc=extra.get("engine_cc", 150),
                bike_type=extra.get("bike_type", "Sport"),
                weekly_discount_pct=extra.get("weekly_discount_pct", 10.0),
            )
        vehicles.append(v)
    return vehicles


# ── Booking persistence ────────────────────────────────────────────────────────

def save_booking(b) -> None:
    with get_conn() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO bookings
            (booking_id, customer_name, customer_phone, vehicle_id,
             start_date, end_date, returned, actual_return_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (b.booking_id, b.customer_name, b.customer_phone,
              b.vehicle.vehicle_id,
              b.start_date.isoformat(), b.end_date.isoformat(),
              int(b.returned),
              b.actual_return_date.isoformat() if b.actual_return_date else None))


def update_booking_return(booking_id: str, actual_return_date: date) -> None:
    with get_conn() as conn:
        conn.execute("""
            UPDATE bookings SET returned=1, actual_return_date=?
            WHERE booking_id=?
        """, (actual_return_date.isoformat(), booking_id))


def load_all_bookings(vehicles_by_id: dict) -> list:
    from models.booking import Booking
    bookings = []
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM bookings").fetchall()
    for row in rows:
        vehicle = vehicles_by_id.get(row["vehicle_id"])
        if vehicle is None:
            continue
        b = Booking(
            customer_name=row["customer_name"],
            customer_phone=row["customer_phone"] or "",
            vehicle=vehicle,
            start_date=date.fromisoformat(row["start_date"]),
            end_date=date.fromisoformat(row["end_date"]),
            booking_id=row["booking_id"],
            returned=bool(row["returned"]),
            actual_return_date=date.fromisoformat(row["actual_return_date"])
            if row["actual_return_date"] else None,
        )
        bookings.append(b)
    return bookings
