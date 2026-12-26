# QuickSheba

QuickSheba is a website where people in Bangladesh can book a home service worker, such as an electrician, plumber or cleaner, from home.

## Problem

Home service workers often do not come on time, and they ask for too much money. In our survey of 14 people, 8 said that charges were unclear or too high.

QuickSheba aims to solve this with fixed time slots, prices shown before booking, and verified workers.

## Main features (planned)

**Visitor**
- Browse and search services
- See offers and reviews
- Create an account

**Customer**
- Book a service for a chosen date and time
- Pay online (demo only) or with cash after the job
- Track, cancel or reschedule a booking
- Rate and review the worker

**Service Provider**
- Register with NID and skills
- Accept or reject job requests
- Update the job status

**Admin**
- Verify service providers
- Manage services, users and offers
- Handle complaints

## Built with

- Python and Django
- SQLite (relational database)

## How to run

On Windows (PowerShell), from the project folder:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver
```

Then open http://localhost:8000

## Team

Group 06, CSE 346.1, Southeast University

- Md Sadikuzzaman
- Saraboni Akter
- Masud Ahmed
- Tanima Akter Zim
