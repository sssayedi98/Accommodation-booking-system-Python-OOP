from __future__ import annotations
from src.booking import Hotel, Storage
from src.booking.utils import ask, parse_date_str

DB_PATH = "data/db.json"

def seed_if_empty(hotel: Hotel) -> None:
    if not hotel.list_rooms():
        hotel.add_room("101", "single", 79.0, capacity=1)
        hotel.add_room("102", "double", 109.0, capacity=2)
        hotel.add_room("201", "suite", 189.0, capacity=3)

def print_rooms(hotel: Hotel) -> None:
    print("\nRooms:")
    for r in hotel.list_rooms():
        print(f"  id={r.id} | #{r.number} | type={r.room_type} | ${r.price_per_night:.2f} | cap={r.capacity}")
    print()

def print_bookings(hotel: Hotel) -> None:
    print("\nBookings:")
    for b in hotel.list_bookings():
        print(f"  id={b.id} | room={b.room_id} | guest={b.guest_id} | {b.check_in}→{b.check_out} | {b.status}")
    print()

def main() -> None:
    hotel = Hotel(Storage(DB_PATH))
    seed_if_empty(hotel)

    while True:
        print("""
== Hotel Booking System ==
1) List rooms
2) Check availability
3) Add guest
4) Create booking
5) Cancel booking
6) List bookings
7) Revenue report
0) Exit
""")
        choice = ask("Choose option: ")
        if choice == "1":
            print_rooms(hotel)
        elif choice == "2":
            try:
                room_id = int(ask("Room id: "))
                ci = parse_date_str(ask("Check-in (YYYY-MM-DD): "))
                co = parse_date_str(ask("Check-out (YYYY-MM-DD): "))
                ok = hotel.is_room_available(room_id, ci, co)
                print("Available" if ok else "Not available")
            except Exception as e:
                print("Error:", e)
        elif choice == "3":
            try:
                name = ask("Guest name: ")
                email = ask("Guest email: ")
                phone = ask("Phone (optional): ")
                g = hotel.add_guest(name, email, phone)
                print(f"Guest created with id={g.id}")
            except Exception as e:
                print("Error:", e)
        elif choice == "4":
            try:
                room_id = int(ask("Room id: "))
                guest_id = int(ask("Guest id: "))
                ci = parse_date_str(ask("Check-in (YYYY-MM-DD): "))
                co = parse_date_str(ask("Check-out (YYYY-MM-DD): "))
                b = hotel.create_booking(room_id, guest_id, ci, co)
                print(f"Booking {b.id} confirmed. Nights={b.nights()}")
            except Exception as e:
                print("Error:", e)
        elif choice == "5":
            try:
                b_id = int(ask("Booking id: "))
                b = hotel.cancel_booking(b_id)
                print(f"Booking {b.id} cancelled.")
            except Exception as e:
                print("Error:", e)
        elif choice == "6":
            print_bookings(hotel)
        elif choice == "7":
            try:
                start = parse_date_str(ask("Start date (YYYY-MM-DD): "))
                end = parse_date_str(ask("End date (YYYY-MM-DD): "))
                print("Revenue: $", hotel.revenue(start, end))
            except Exception as e:
                print("Error:", e)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
