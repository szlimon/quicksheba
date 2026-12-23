# QuickSheba

**A Home Service Booking and Management in Bangladesh**

QuickSheba is a web-based platform that connects customers with verified home service providers such as electricians, plumbers, cleaners and AC technicians.

> Status: in development. The features below are planned and will be ticked off as they are finished.

## Planned features

**Visitor**
- [ ] Browse and search services
- [ ] View service details, offers and reviews
- [ ] Register an account

**Customer**
- [ ] Log in
- [ ] Book a service with date and time
- [ ] Make a payment (demo only) or choose cash on service
- [ ] Track, cancel and reschedule a booking
- [ ] View booking history
- [ ] Rate and review a provider

**Service Provider**
- [ ] Register with NID and skills
- [ ] Manage profile and availability
- [ ] Accept or reject job requests
- [ ] Update job status
- [ ] View earnings

**Admin**
- [ ] Verify or suspend service providers
- [ ] Manage services, users and offers
- [ ] Monitor bookings
- [ ] Handle complaints
- [ ] Generate reports

## Database

QuickSheba uses a relational database with these tables:

Customer, ServiceProvider, Admin, Service, ProviderService, Booking, Payment, Review, Offer, Complaint

## How to run

Built with Python and Django. SQLite is used during development, so no database server is needed.

On Windows (PowerShell), from the project folder:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe src\manage.py migrate
.venv\Scripts\python.exe src\manage.py runserver
```

Then open http://localhost:8000

To run the tests:

```powershell
.venv\Scripts\python.exe src\manage.py test src
```

## Folder structure

| Folder | Contents |
|---|---|
| `docs/` | Project documents and progress log |
| `database/` | Database design and scripts |
| `src/` | Application source code |

## Team

Group 06, CSE 346.1 (Information System Design & Software Engineering Lab), Southeast University

- Md Sadikuzzaman
- Saraboni Akter
- Masud Ahmed
- Tanima Akter Zim

Course instructor: Ashek Seum
