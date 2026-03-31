from src.bus import Bus
from src.booking import Booking
from src.passenger import Passenger
from src.data_manager import DataManager

class BusService:
    def __init__(self):
        self.buses = DataManager.load_data("buses.dat")
        self.bookings = DataManager.load_data("bookings.dat")

        # Seed dummy data on first run
        if not self.buses:
            self.buses.append(Bus("B-101", "New York", "Boston", 45.00))
            self.buses.append(Bus("B-102", "New York", "Washington", 50.00))
            self.buses.append(Bus("B-103", "Boston", "Chicago", 120.00))
            self.save_all()

    def get_all_buses(self):
        return self.buses

    def get_all_bookings(self):
        return self.bookings

    def find_bus(self, bus_id):
        for b in self.buses:
            if b.bus_id.lower() == bus_id.lower():
                return b
        return None

    def book_ticket(self, bus_id, p_name, p_phone, p_age, row, col):
        bus = self.find_bus(bus_id)
        
        if not bus:
            return "Bus not found."
            
        if bus.is_seat_booked(row, col):
            return "Seat already booked!"

        bus.book_seat(row, col)
        passenger = Passenger(p_name, p_phone, p_age)
        new_booking = Booking(bus_id, passenger, row, col)
        self.bookings.append(new_booking)
        
        self.save_all()
        return f"SUCCESS! {new_booking}"

    def save_all(self):
        DataManager.save_data(self.buses, "buses.dat")
        DataManager.save_data(self.bookings, "bookings.dat")