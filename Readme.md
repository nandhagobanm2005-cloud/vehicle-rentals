# 🚗 DriveEase — Vehicle Rental System
> Team 3 · HACKATHON 2025 · Transportation / Rental Operations

---

## Setup & Run

```bash
pip install streamlit
cd vehicle_rental
streamlit run main.py
```

---

## Project Structure

| File | Responsibility |
|---|---|
| `main.py` | Streamlit UI — all 5 pages |
| `models/vehicle.py` | `Vehicle` (ABC), `Car`, `Bike` |
| `models/booking.py` | `Booking` dataclass |
| `manager.py` | `RentalManager` orchestration |
| `storage.py` | SQLite persistence layer |
| `utils.py` | Date helpers, cost formatters |

---

## Class Architecture

### Vehicle (Abstract Base Class)
- **Attributes:** vehicle_id, brand, model, rate_per_day, is_available, year, color
- **Abstract method:** calculate_cost(days) -> float
- **Concrete methods:** rent(), return_vehicle(), to_dict()

### Car(Vehicle)
- **Extra attrs:** seat_count, fuel_type, has_ac, ac_surcharge_per_day
- **calculate_cost:** rate x days + (AC_surcharge x days if has_ac)

### Bike(Vehicle)
- **Extra attrs:** engine_cc, bike_type (Sport/Cruiser/Scooter/Adventure)
- **calculate_cost:** rate x days with 10% discount for 7+ day rentals

### Booking (dataclass)
- duration_days(), total_cost(), final_cost() (with late surcharge)
- Late surcharge: 20% of daily rate x overdue days

### RentalManager
- add_vehicle(), rent_vehicle(), process_return(), fleet_report()
- Seeds 5 Cars + 5 Bikes on first run

---

## Features

- Fleet Management — Add cars/bikes, filter by type/fuel/availability
- Book a Vehicle — Customer details, date picker, live cost breakdown
- Return Vehicle — Actual return date, auto late surcharge invoice
- Dashboard — Live stats, active bookings, recent returns
- Booking History — Active / Completed / All tabs
- SQLite persistence — Bookings survive restarts

---

## OOP Highlights

| Principle | Implementation |
|---|---|
| Abstraction | Vehicle ABC with @abstractmethod calculate_cost() |
| Inheritance | Car and Bike extend Vehicle |
| Polymorphism | calculate_cost() behaves differently per subclass |
| Encapsulation | rent() / return_vehicle() manage is_available internally |
| Dataclass | Booking uses @dataclass for clean data modeling |
