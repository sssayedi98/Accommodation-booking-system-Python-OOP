from datetime import date
from src.booking import Hotel, Storage

def fresh_hotel(tmp_path):
    db = tmp_path / "db.json"
    hotel = Hotel(Storage(str(db)))
    r = hotel.add_room("101", "single", 100.0, 1)
    g = hotel.add_guest("Test Guest", "t@example.com")
    return hotel, r, g

def test_no_double_booking(tmp_path):
    hotel, r, g = fresh_hotel(tmp_path)
    hotel.create_booking(r.id, g.id, date(2025,1,1), date(2025,1,3))
    assert hotel.is_room_available(r.id, date(2025,1,3), date(2025,1,5)) is True
    assert hotel.is_room_available(r.id, date(2025,1,2), date(2025,1,4)) is False

def test_revenue(tmp_path):
    hotel, r, g = fresh_hotel(tmp_path)
    hotel.create_booking(r.id, g.id, date(2025,1,1), date(2025,1,4))  # 3 nights * $100
    assert hotel.revenue(date(2025,1,1), date(2025,1,31)) == 300.0
