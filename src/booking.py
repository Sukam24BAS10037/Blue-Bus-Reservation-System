import time
from datetime import datetime

class Booking:
    def __init__(self, bus_id, passenger, seat_row, seat_col):
        # Generate unique ID using current timestamp in milliseconds
        self.booking_id = f"TKT-{int(time.time() * 1000)}"
        self.bus_id = bus_id
        self.passenger = passenger
        self.seat_row = seat_row
        self.seat_col = seat_col
        self.booking_date = datetime.now()

    def __str__(self):
        # Convert 0 to 'A', 1 to 'B', etc.
        col_char = chr(ord('A') + self.seat_col)
        date_str = self.booking_date.strftime("%a %b %d %H:%M:%S %Y")
        
        return (f"Ticket: {self.booking_id} | Date: {date_str} | "
                f"Bus: {self.bus_id} | Seat: {self.seat_row + 1}{col_char} | "
                f"Passenger: {self.passenger}")