from datetime import date
from typing import List, Optional, Dict
from models.vehicle import Vehicle, Car, Bike
from models.booking import Booking
import storage


class RentalManager:
    """Orchestrates fleet management and rental lifecycle."""

    def __init__(self):
        storage.init_db()
        self.fleet: List[Vehicle] = storage.load_all_vehicles()
        vehicles_by_id = {v.vehicle_id: v for v in self.fleet}
        self.bookings: List[Booking] = storage.load_all_bookings(vehicles_by_id)

        # Seed demo data if fleet is empty
        if not self.fleet:
            self._seed_demo_data()

    # ── Fleet ────────────────────────────────────────────────────────────────

    def add_vehicle(self, vehicle: Vehicle) -> bool:
        """Add a vehicle to the fleet and persist it."""
        if any(v.vehicle_id == vehicle.vehicle_id for v in self.fleet):
            return False
        self.fleet.append(vehicle)
        storage.save_vehicle(vehicle)
        return True

    def get_vehicle(self, vehicle_id: str) -> Optional[Vehicle]:
        return next((v for v in self.fleet if v.vehicle_id == vehicle_id), None)

    def available_vehicles(self, vtype: str = "All") -> List[Vehicle]:
        result = [v for v in self.fleet if v.is_available]
        if vtype == "Car":
            result = [v for v in result if isinstance(v, Car)]
        elif vtype == "Bike":
            result = [v for v in result if isinstance(v, Bike)]
        return result

    def fleet_report(self) -> Dict:
        total = len(self.fleet)
        available = sum(1 for v in self.fleet if v.is_available)
        cars = sum(1 for v in self.fleet if isinstance(v, Car))
        bikes = sum(1 for v in self.fleet if isinstance(v, Bike))
        return {
            "total": total,
            "available": available,
            "rented": total - available,
            "cars": cars,
            "bikes": bikes,
        }

    # ── Rental lifecycle ─────────────────────────────────────────────────────

    def rent_vehicle(self, vehicle_id: str, customer_name: str,
                     customer_phone: str, start_date: date,
                     end_date: date) -> Optional[Booking]:
        """Book a vehicle. Returns Booking or None if unavailable."""
        vehicle = self.get_vehicle(vehicle_id)
        if vehicle is None or not vehicle.is_available:
            return None
        if end_date <= start_date:
            return None

        vehicle.rent()
        storage.update_vehicle_availability(vehicle_id, False)

        booking = Booking(
            customer_name=customer_name,
            customer_phone=customer_phone,
            vehicle=vehicle,
            start_date=start_date,
            end_date=end_date,
        )
        self.bookings.append(booking)
        storage.save_booking(booking)
        return booking

    def process_return(self, booking_id: str,
                       actual_return_date: Optional[date] = None) -> Optional[Booking]:
        """Mark booking as returned and unlock the vehicle."""
        booking = next((b for b in self.bookings if b.booking_id == booking_id), None)
        if booking is None or booking.returned:
            return None

        ret_date = actual_return_date or date.today()
        booking.returned = True
        booking.actual_return_date = ret_date
        booking.vehicle.return_vehicle()

        storage.update_vehicle_availability(booking.vehicle.vehicle_id, True)
        storage.update_booking_return(booking_id, ret_date)
        storage.save_booking(booking)
        return booking

    def active_bookings(self) -> List[Booking]:
        return [b for b in self.bookings if not b.returned]

    def completed_bookings(self) -> List[Booking]:
        return [b for b in self.bookings if b.returned]

    # ── Seed ─────────────────────────────────────────────────────────────────

    def _seed_demo_data(self) -> None:
        demo_vehicles = [
            Car("C001", "Maruti", "Swift Dzire", 1200, year=2022, color="Pearl White",
                seat_count=5, fuel_type="Petrol", has_ac=True),
            Car("C002", "Hyundai", "Creta", 2200, year=2023, color="Typhoon Silver",
                seat_count=5, fuel_type="Diesel", has_ac=True),
            Car("C003", "Tata", "Nexon EV", 2800, year=2023, color="Pristine White",
                seat_count=5, fuel_type="Electric", has_ac=True),
            Car("C004", "Mahindra", "Bolero", 1800, year=2021, color="Rocky Beige",
                seat_count=7, fuel_type="Diesel", has_ac=False),
            Car("C005", "Honda", "City", 1600, year=2022, color="Lunar Silver",
                seat_count=5, fuel_type="Petrol", has_ac=True),
            Bike("B001", "Royal Enfield", "Classic 350", 900, year=2022, color="Stealth Black",
                 engine_cc=350, bike_type="Cruiser"),
            Bike("B002", "KTM", "Duke 390", 1100, year=2023, color="Orange",
                 engine_cc=390, bike_type="Sport"),
            Bike("B003", "Honda", "Activa 6G", 500, year=2022, color="Pearl Selene White",
                 engine_cc=110, bike_type="Scooter"),
            Bike("B004", "Bajaj", "Pulsar NS200", 800, year=2021, color="Burnt Red",
                 engine_cc=200, bike_type="Sport"),
            Bike("B005", "Royal Enfield", "Himalayan", 1300, year=2023, color="Granite Black",
                 engine_cc=411, bike_type="Adventure"),
        ]
        for v in demo_vehicles:
            self.add_vehicle(v)
