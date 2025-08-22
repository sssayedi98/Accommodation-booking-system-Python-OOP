# Hotel Booking System (Python, OOP)

**Object-Oriented Python** project that models a small hotel's rooms, guests, and bookings.  
Designed as a **portfolio piece for recruiters**: clear structure, clean code, and a concise demo.

> Tech: Python 3 · OOP design · JSON persistence · CLI demo · Unit tests

---

## 💡 What this shows
- **OOP fundamentals** — classes: `Hotel`, `Room`, `Guest`, `Booking`
- **Business logic** — availability checks (no double-booking), pricing, revenue
- **Persistence** — lightweight JSON storage (`data/db.json`)
- **Testing mindset** — a couple of unit tests for core rules
- **Communication** — this README + optional notebook walkthrough

---

## 🚀 Quick start
```bash
python main.py
```
You'll get a simple menu to:
- list rooms
- check availability for dates
- add a guest
- create/cancel a booking
- see revenue in a date range

No external dependencies; works with standard Python 3.

---

## 🗂 Project layout
```
.
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── accommodation-booking-system.ipynb   # optional walkthrough notebook
├── data/
│   └── db.json
├── src/
│   └── booking/
│       ├── __init__.py
│       ├── models.py
│       ├── hotel.py
│       ├── storage.py
│       └── utils.py
├── tests/
│   └── test_booking.py
└── main.py
```

---

## 📝 Notes for reviewers
- **Stdlib only** (no third‑party packages), to keep focus on design and logic.
- **Clean commit history** and **MIT license** included.
- The JSON storage is intentionally simple; could be swapped for a DB if needed.

---

## 📄 License
MIT — see `LICENSE`.
