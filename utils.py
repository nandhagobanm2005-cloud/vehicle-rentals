from datetime import date, timedelta


def fmt_inr(amount: float) -> str:
    """Format a number as Indian Rupees."""
    return f"₹{amount:,.2f}"


def days_between(start: date, end: date) -> int:
    return max(1, (end - start).days)


def today() -> date:
    return date.today()


def date_range_valid(start: date, end: date) -> bool:
    return end > start


def vehicle_badge(vehicle) -> str:
    from models.vehicle import Car, Bike
    if isinstance(vehicle, Car):
        icon = "🚗"
        detail = f"{vehicle.fuel_type} · {'AC' if vehicle.has_ac else 'No AC'} · {vehicle.seat_count} seats"
    else:
        icon = "🏍️"
        detail = f"{vehicle.engine_cc}cc · {vehicle.bike_type}"
    return f"{icon} {vehicle.brand} {vehicle.model} — {detail}"


def cost_breakdown(vehicle, days: int) -> dict:
    """Return a cost breakdown dict for display."""
    from models.vehicle import Car, Bike
    base = vehicle.rate_per_day * days
    if isinstance(vehicle, Car):
        ac = vehicle.ac_surcharge_per_day * days if vehicle.has_ac else 0
        return {
            "Base cost": base,
            "AC surcharge": ac,
            "Total": vehicle.calculate_cost(days),
        }
    else:
        total = vehicle.calculate_cost(days)
        discount = base - total if days >= 7 else 0
        return {
            "Base cost": base,
            f"Weekly discount ({vehicle.weekly_discount_pct}%)": -discount,
            "Total": total,
        }
