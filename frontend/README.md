# Frontend Architecture – PEACOCK

As specified in `implementation.md` (Section 3: Technology Stack & Section 16: Project Architecture), the frontend is built using server-side Jinja2 templates, Bootstrap 5, Chart.js, and custom brand CSS/JS:

- `app/templates/`: Jinja2 templates divided into:
  - `public/`: Public website (Home, Venues, Packages, Services, About, Contact, Login, Register, Digital Invitation & RSVP).
  - `customer/`: Customer portal (Dashboard, Profile, Booking Wizard, Guests, Invitations, Seating Planner, Budget Tracker, Payments, Schedules, Feedback).
  - `admin/`: Super administrator portal (Dashboard, Users, Venues, Blackout Availability, Bookings, Packages, Vendors, Catering, Payments, Reports, Audit Logs).
  - `base.html`: Main responsive layout with dual-theme toggle engine (Light, Dark, System Default).
- `app/static/`:
  - `css/peacock.css`: Design system tokens and complete dual-theme stylesheet.
  - `js/peacock.js`: Zero-flash theme switcher, Chart.js dynamic theme synchronizer, and UX helpers.
  - `images/`: Brand photography, venue hall decorations, 13 wedding invitation cards, Myanmar & International catering cuisine, and payment receipt samples.
