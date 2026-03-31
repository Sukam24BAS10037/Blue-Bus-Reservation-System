import sys
from src.bus_service import BusService

service = BusService()

def main():
    print("============================================")
    print("   BLUE BUS - Bus Reservation System v1.0   ")
    print("============================================")

    while True:
        print("\n--- MAIN MENU ---")
        print("1. View All Buses")
        print("2. Book a Ticket")
        print("3. View All Bookings (Admin)")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            view_buses()
        elif choice == '2':
            book_ticket()
        elif choice == '3':
            view_bookings()
        elif choice == '4':
            print("Exiting... Have a safe journey!")
            sys.exit(0)
        else:
            print("Invalid choice. Try 1-4.")

def view_buses():
    print("\n--- AVAILABLE BUSES ---")
    for b in service.get_all_buses():
        print(b)

def view_bookings():
    print("\n--- BOOKING HISTORY ---")
    for b in service.get_all_bookings():
        print(b)

def book_ticket():
    bus_id = input("Enter Bus ID to book (e.g., B-101): ")
    bus = service.find_bus(bus_id)

    if not bus:
        print("Bus not found!")
        return

    # THE INNOVATION: VISUAL SEAT MAP
    print(f"\n--- SEAT MAP for {bus.bus_id} ---")
    print("      A   B       C   D")
    
    seats = bus.seats
    for i in range(len(seats)):
        row_label = f"Row {i + 1}"
        if i < 9: row_label += " "
        print(f"{row_label}| ", end="")
        
        for j in range(len(seats[i])):
            if j == 2:
                print("    ", end="") # Aisle space
                
            if seats[i][j]:
                print("[X] ", end="")
            else:
                print("[ ] ", end="")
        print()
    print("---------------------------")

    try:
        row = int(input("Enter Row Number (1-10): ")) - 1
        col = int(input("Enter Column (A=1, B=2, C=3, D=4): ")) - 1

        name = input("Enter Passenger Name: ")
        phone = input("Enter Phone: ")
        age = int(input("Enter Age: "))

        result = service.book_ticket(bus_id, name, phone, age, row, col)
        print(f"\n>> {result}")
        
    except ValueError:
        print("Error processing input. Please enter valid numbers for Row, Column, and Age.")

if __name__ == "__main__":
    main()