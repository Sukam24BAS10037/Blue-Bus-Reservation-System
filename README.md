# 🚌 Blue Bus - Bus Reservation System v1.0
A clean, modular command-line application built in Python for managing bus reservations. This system allows users to view available buses, book tickets, and allows administrators to view all system bookings.
### 🌟 Features
* **View All Buses:** Browse a list of available buses, routes, and timings.
* **Book a Ticket:** Secure a seat on a preferred bus using an interactive CLI menu.
* **View All Bookings (Admin):** Administrative view to track all passenger reservations.
* **Modular Architecture:** Clean Object-Oriented Design separating data management, business logic, and user interface.
### 📂 Project Structure
```
PYTHONPROJECT/
│
├── main.py                # Main entry point and CLI menu
└── src/                   # Source code modules
    ├── booking.py         # Booking model/logic
    ├── bus.py             # Bus model/properties
    ├── bus_service.py     # Core business logic for routing/booking
    ├── data_manager.py    # Database/File handling logic
    └── passenger.py       # Passenger model/properties
```
### 🚀 How to Run
1. **Clone the repository:**
```
git clone [https://github.com/Sukam24BAS10037/Blue-Bus-Reservation-System.git](https://github.com/Sukam24BAS10037/Blue-Bus-Reservation-System.git)
cd Blue-Bus-Reservation-System
```
2. **Run the application:** Ensure you are in the root directory (where `main.py` is located), then execute:
```
python main.py

```
### 🛠️ Tech Stack
* Language: Python 3.x
* Interface: Command Line Interface (CLI)
### 📝 Recent Updates
* Restructured project architecture by moving `main.py` to the root directory to permanently resolve Python ModuleNotFoundError` issues and improve standard packaging practices.
