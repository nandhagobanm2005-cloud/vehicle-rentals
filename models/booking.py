from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Optional
import uuid

from models.vehicle import Vehicle


@dataclass
class Booking:
    """Represents a vehicle rental booking."""
    customer_name: str
    customer_phone: str
    vehicle: Vehicle
    start_date: date
    end_date: date
    booking_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8].upper())
    returned: bool = False
    actual_return_date: Optional[date] = None
    late_surcharge_pct: float = 20.0   # % per overdue day

    def duration_days(self) -> int:
        """Planned rental duration in days."""
        return max(1, (self.end_date - self.start_date).days)

    def total_cost(self) -> float:
        """Planned cost using vehicle's calculate_cost()."""
        return self.vehicle.calculate_cost(self.duration_days())

    def final_cost(self) -> float:
        """
        Actual cost including late surcharge if returned after end_date.
        Late surcharge: 20% of daily rate × overdue days.
        """
        if self.actual_return_date and self.actual_return_date > self.end_date:
            overdue_days = (self.actual_return_date - self.end_date).days
            surcharge = (self.vehicle.rate_per_day * self.late_surcharge_pct / 100) * overdue_days
            return round(self.total_cost() + surcharge, 2)
        return self.total_cost()

    def overdue_days(self) -> int:
        if self.actual_return_date and self.actual_return_date > self.end_date:
            return (self.actual_return_date - self.end_date).days
        return 0

    def to_dict(self) -> dict:
        return {
            "booking_id": self.booking_id,
            "customer_name": self.customer_name,
            "customer_phone": self.customer_phone,
            "vehicle_id": self.vehicle.vehicle_id,
            "vehicle_brand": self.vehicle.brand,
            "vehicle_model": self.vehicle.model,
            "vehicle_type": self.vehicle.vehicle_type(),
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
            "duration_days": self.duration_days(),
            "total_cost": self.total_cost(),
            "returned": self.returned,
            "actual_return_date": self.actual_return_date.isoformat() if self.actual_return_date else None,
            "final_cost": self.final_cost(),
            "overdue_days": self.overdue_days(),
        }
