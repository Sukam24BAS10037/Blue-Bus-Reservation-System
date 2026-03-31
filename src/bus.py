class Bus:
    def __init__(self, bus_id, source, destination, price):
        self.bus_id = bus_id
        self.source = source
        self.destination = destination
        self.price = price
        # 10 rows, 4 columns (initialized to False/Empty)
        self.seats = [[False for _ in range(4)] for _ in range(10)]

    def get_route(self):
        return f"{self.source} -> {self.destination}"

    def is_seat_booked(self, row, col):
        return self.seats[row][col]

    def book_seat(self, row, col):
        self.seats[row][col] = True

    def __str__(self):
        return f"Bus [{self.bus_id}] {self.source} to {self.destination} (${self.price})"