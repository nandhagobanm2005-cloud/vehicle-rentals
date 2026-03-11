"""
bookings_live.py
================
Writes every booking event to  bookings_live.txt  in real time.
Open bookings_live.txt in VS Code and it auto-refreshes as you book/return.

Functions
---------
  write_full_log(bookings)        - rewrite entire file from current booking list
  append_booking_event(booking)   - append a NEW BOOKING line
  append_return_event(booking)    - append a RETURNED line
  read_live_log()                 - return full file text (for debugging)
"""

import pathlib
from datetime import date, datetime
from models.vehicle import Car, Bike

LIVE_TXT = pathlib.Path("bookings_live.txt")

# ─────────────────────────────────────────────────────────────────
_HDR = "=" * 72
_DIV = "-" * 72


def _vehicle_detail(v) -> str:
    if isinstance(v, Car):
        return (f"{v.fuel_type} | {'AC' if v.has_ac else 'No AC'} | "
                f"{v.seat_count} seats | ₹{v.rate_per_day:,.0f}/day")
    else:
        return (f"{v.engine_cc}cc | {v.bike_type} | "
                f"₹{v.rate_per_day:,.0f}/day")


def _fmt(val) -> str:
    return f"₹{val:,.2f}"


# ─────────────────────────────────────────────────────────────────
def write_full_log(bookings) -> None:
    """
    Rewrite bookings_live.txt with ALL bookings.
    Called on app startup and after every change so the file is always fresh.
    """
    lines = []
    lines.append(_HDR + "\n")
    lines.append("  NANDHA RENTAL VEHICLE — LIVE BOOKINGS LOG\n")
    lines.append(f"  Last updated : {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}\n")
    lines.append(f"  Total entries: {len(bookings)}\n")
    lines.append(f"  Active       : {sum(1 for b in bookings if not b.returned)}\n")
    lines.append(f"  Returned     : {sum(1 for b in bookings if b.returned)}\n")
    lines.append(_HDR + "\n\n")

    if not bookings:
        lines.append("  (No bookings yet — start booking to see entries here)\n")
    else:
        for idx, b in enumerate(reversed(bookings), 1):
            v = b.vehicle
            status = "✅ RETURNED" if b.returned else "🔴 ACTIVE"
            lines.append(_DIV + "\n")
            lines.append(f"  [{idx:02d}]  Booking ID : {b.booking_id}   |   {status}\n")
            lines.append(_DIV + "\n")
            lines.append(f"  Customer     : {b.customer_name}\n")
            lines.append(f"  Phone        : {b.customer_phone or 'N/A'}\n")
            lines.append(f"  Vehicle      : {v.brand} {v.model}  [{v.vehicle_id}]  ({v.year})\n")
            lines.append(f"  Type/Detail  : {_vehicle_detail(v)}\n")
            lines.append(f"  Rental Period: {b.start_date}  →  {b.end_date}  ({b.duration_days()} day(s))\n")
            lines.append(f"  Base Cost    : {_fmt(b.total_cost())}\n")
            if b.returned:
                lines.append(f"  Returned On  : {b.actual_return_date}\n")
                od = b.overdue_days()
                if od:
                    surcharge = v.rate_per_day * 0.20 * od
                    lines.append(f"  Overdue      : {od} day(s) — surcharge {_fmt(surcharge)}\n")
                lines.append(f"  FINAL TOTAL  : {_fmt(b.final_cost())}\n")
            else:
                lines.append(f"  Due Back     : {b.end_date}\n")
                lines.append(f"  Est. Total   : {_fmt(b.total_cost())}\n")
            lines.append("\n")

    with open(LIVE_TXT, "w", encoding="utf-8") as f:
        f.writelines(lines)


def append_booking_event(booking) -> None:
    """Quick append when a new booking is created (non-destructive)."""
    v = booking.vehicle
    with open(LIVE_TXT, "a", encoding="utf-8") as f:
        f.write(_DIV + "\n")
        f.write(f"  ➕ NEW BOOKING  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"  Booking ID : {booking.booking_id}\n")
        f.write(f"  Customer   : {booking.customer_name}  |  {booking.customer_phone or 'N/A'}\n")
        f.write(f"  Vehicle    : {v.brand} {v.model} [{v.vehicle_id}]\n")
        f.write(f"  Period     : {booking.start_date} → {booking.end_date}  ({booking.duration_days()} days)\n")
        f.write(f"  Est. Cost  : {_fmt(booking.total_cost())}\n")
        f.write(_DIV + "\n\n")


def append_return_event(booking) -> None:
    """Quick append when a vehicle is returned."""
    v = booking.vehicle
    with open(LIVE_TXT, "a", encoding="utf-8") as f:
        f.write(_DIV + "\n")
        f.write(f"  ↩️  RETURN   {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"  Booking ID : {booking.booking_id}\n")
        f.write(f"  Customer   : {booking.customer_name}\n")
        f.write(f"  Vehicle    : {v.brand} {v.model} [{v.vehicle_id}]\n")
        f.write(f"  Returned   : {booking.actual_return_date}\n")
        od = booking.overdue_days()
        if od:
            f.write(f"  Overdue    : {od} day(s)\n")
        f.write(f"  FINAL TOTAL: {_fmt(booking.final_cost())}\n")
        f.write(_DIV + "\n\n")


def read_live_log() -> str:
    """Return full file text — useful for debugging."""
    if not LIVE_TXT.exists():
        return "(bookings_live.txt not yet created)"
    return LIVE_TXT.read_text(encoding="utf-8")
