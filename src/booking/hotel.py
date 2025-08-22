from __future__ import annotations
from typing import List, Optional
from datetime import date
from .models import Room, Guest, Booking
from .storage import Storage


def ranges_overlap(a_start: date, a_end: date, b_start: date, b_end: date) -> bool:
    return a_start < b_end and b_start < a_end  # treat end as exclusive


class Hotel:
    def __init__(self, storage: Storage):
        self.storage = storage

    # Rooms
    def add_room(self, number: str, room_type: str, price_per_night: float, capacity: int = 1) -> Room:
        room_id = self.storage.next_id("room")
        room = Room(id=room_id, number=number, room_type=room_type, price_per_night=price_per_night, capacity=capacity)
        rooms = self.storage.get_all("rooms")
        rooms.append(room.to_dict())
        self.storage.set_all("rooms", rooms)
        return room

    def list_rooms(self) -> List[Room]:
        return [Room(**r) for r in self.storage.get_all("rooms")]

    # Guests
    def add_guest(self, name: str, email: str, phone: str = "") -> Guest:
        guest_id = self.storage.next_id("guest")
        guest = Guest(id=guest_id, name=name, email=email, phone=phone)
        guests = self.storage.get_all("guests")
        guests.append(guest.to_dict())
        self.storage.set_all("guests", guests)
        return guest

    def list_guests(self) -> List[Guest]:
        return [Guest(**g) for g in self.storage.get_all("guests")]

    # Bookings
    def list_bookings(self, status: Optional[str] = None) -> List[Booking]:
        bookings = [Booking.from_dict(b) for b in self.storage.get_all("bookings")]
        if status:
            bookings = [b for b in bookings if b.status == status]
        return bookings

    def is_room_available(self, room_id: int, check_in: date, check_out: date) -> bool:
        for b in self.list_bookings(status="confirmed"):
            if b.room_id == room_id and ranges_overlap(b.check_in, b.check_out, check_in, check_out):
                return False
        return True

    def create_booking(self, room_id: int, guest_id: int, check_in: date, check_out: date) -> Booking:
        if not any(r.id == room_id for r in self.list_rooms()):
            raise ValueError(f"Room {room_id} not found")
        if not any(g.id == guest_id for g in self.list_guests()):
            raise ValueError(f"Guest {guest_id} not found")
        if check_out <= check_in:
            raise ValueError("check_out must be after check_in")
        if not self.is_room_available(room_id, check_in, check_out):
            raise ValueError("Room not available for that date range")

        booking_id = self.storage.next_id("booking")
        booking = Booking(id=booking_id, room_id=room_id, guest_id=guest_id, check_in=check_in, check_out=check_out)
        all_b = [b.to_dict() for b in self.list_bookings()]  # include cancelled for history
        all_b.append(booking.to_dict())
        self.storage.set_all("bookings", all_b)
        return booking

    def cancel_booking(self, booking_id: int) -> Booking:
        updated = []
        found = None
        for b in self.list_bookings():
            if b.id == booking_id:
                b.status = "cancelled"
                found = b
            updated.append(b.to_dict())
        if not found:
            raise ValueError(f"Booking {booking_id} not found")
        self.storage.set_all("bookings", updated)
        return found

    def booking_price(self, booking: Booking) -> float:
        room = next(r for r in self.list_rooms() if r.id == booking.room_id)
        return booking.nights() * room.price_per_night

    def revenue(self, start: date, end: date) -> float:
        total = 0.0
        for b in self.list_bookings(status="confirmed"):
            if b.check_in < end and start < b.check_out:
                total += self.booking_price(b)
        return round(total, 2)
