from __future__ import annotations
import json
from typing import Dict, List, Any
from pathlib import Path


class Storage:
    """
    Super-lightweight JSON file storage.
    """
    def __init__(self, path: str):
        self.path = Path(path)
        if not self.path.exists():
            self._bootstrap()

    def _bootstrap(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "rooms": [],
            "guests": [],
            "bookings": [],
            "counters": {"room": 0, "guest": 0, "booking": 0},
        }
        self._write(data)

    def _read(self) -> Dict[str, Any]:
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: Dict[str, Any]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_all(self, key: str):
        return list(self._read()[key])

    def set_all(self, key: str, value):
        data = self._read()
        data[key] = value
        self._write(data)

    def next_id(self, kind: str) -> int:
        data = self._read()
        data["counters"][kind] += 1
        self._write(data)
        return data["counters"][kind]
