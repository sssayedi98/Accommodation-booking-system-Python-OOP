from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import date, datetime
from typing import Dict, Literal


def parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()


@dataclass
class Room:
    id: int
    number: str
    room_type: Literal["single", "double", "suite"]
    price_per_night: float
    capacity: int = 1

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Guest:
    id: int
    name: str
    email: str
    phone: str = ""

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Booking:
    id: int
    room_id: int
    guest_id: int
    check_in: date
    check_out: date
    status: Literal["confirmed", "cancelled"] = "confirmed"

    def nights(self) -> int:
        return (self.check_out - self.check_in).days

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "room_id": self.room_id,
            "guest_id": self.guest_id,
            "check_in": self.check_in.isoformat(),
            "check_out": self.check_out.isoformat(),
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, d: Dict) -> "Booking":
        return cls(
            id=int(d["id"]),
            room_id=int(d["room_id"]),
            guest_id=int(d["guest_id"]),
            check_in=parse_date(d["check_in"]) if isinstance(d["check_in"], str) else d["check_in"],
            check_out=parse_date(d["check_out"]) if isinstance(d["check_out"], str) else d["check_out"],
            status=d.get("status", "confirmed"),
        )
