from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Vehicle(ABC):
    """Abstract base class for all vehicles in the rental fleet."""
    vehicle_id: str
    brand: str
    model: str
    rate_per_day: float
    is_available: bool = True
    year: int = 2020
    color: str = "White"
    image_url: str = ""

    @abstractmethod
    def calculate_cost(self, days: int) -> float:
        """Calculate rental cost — must be overridden by subclasses."""
        pass

    def rent(self) -> bool:
        """Mark vehicle as rented. Returns True if successful."""
        if not self.is_available:
            return False
        self.is_available = False
        return True

    def return_vehicle(self) -> None:
        """Mark vehicle as available again."""
        self.is_available = True

    def vehicle_type(self) -> str:
        return self.__class__.__name__

    def to_dict(self) -> dict:
        return {
            "vehicle_id": self.vehicle_id,
            "type": self.vehicle_type(),
            "brand": self.brand,
            "model": self.model,
            "rate_per_day": self.rate_per_day,
            "is_available": self.is_available,
            "year": self.year,
            "color": self.color,
        }

    def __str__(self) -> str:
        status = "Available" if self.is_available else "Rented"
        return f"[{self.vehicle_id}] {self.brand} {self.model} ({self.year}) — ₹{self.rate_per_day}/day — {status}"


@dataclass
class Car(Vehicle):
    """Car subclass with AC surcharge pricing."""
    seat_count: int = 5
    fuel_type: str = "Petrol"   # Petrol | Diesel | Electric | CNG
    has_ac: bool = True
    ac_surcharge_per_day: float = 200.0

    def calculate_cost(self, days: int) -> float:
        """Daily rate × days + AC surcharge if applicable."""
        base = self.rate_per_day * days
        ac_extra = self.ac_surcharge_per_day * days if self.has_ac else 0
        return round(base + ac_extra, 2)

    def to_dict(self) -> dict:
        d = super().to_dict()
        d.update({
            "seat_count": self.seat_count,
            "fuel_type": self.fuel_type,
            "has_ac": self.has_ac,
            "ac_surcharge_per_day": self.ac_surcharge_per_day,
        })
        return d

    def __str__(self) -> str:
        ac = "AC" if self.has_ac else "No AC"
        return super().__str__() + f" | {self.seat_count} seats | {self.fuel_type} | {ac}"


@dataclass
class Bike(Vehicle):
    """Bike subclass with week-long discount pricing."""
    engine_cc: int = 150
    bike_type: str = "Sport"    # Sport | Cruiser | Scooter | Adventure
    weekly_discount_pct: float = 10.0   # % discount for 7+ day rentals

    def calculate_cost(self, days: int) -> float:
        """Daily rate × days with 10% discount for 7+ day rentals."""
        base = self.rate_per_day * days
        if days >= 7:
            discount = base * (self.weekly_discount_pct / 100)
            return round(base - discount, 2)
        return round(base, 2)

    def to_dict(self) -> dict:
        d = super().to_dict()
        d.update({
            "engine_cc": self.engine_cc,
            "bike_type": self.bike_type,
            "weekly_discount_pct": self.weekly_discount_pct,
        })
        return d

    def __str__(self) -> str:
        return super().__str__() + f" | {self.engine_cc}cc | {self.bike_type}"
