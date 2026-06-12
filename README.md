# Sports Booking App

A web application for booking sports facilities, built with **Flask**, **SQLite**, and a custom **blockchain** module for tamper-proof booking records. Users can sign up, browse available sports venues, make bookings, and verify booking integrity on-chain.

## Features

- **User auth** — sign up, sign in, session management
- **Sports booking** — select sport, location, and time slot
- **Blockchain verification** — each booking is hashed and stored on a custom blockchain for audit trail
- **Dashboard** — view upcoming and past bookings
- **Coaching section** — browse coaching options
- **Community chat** — basic chat page
- **Payment flow** — payment UI page

## Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite (`database.db`)
- **Blockchain:** Custom Python blockchain (`blockchain.py`) using SHA-256 hashing
- **Frontend:** HTML/CSS templates with Jinja2

## Setup

```bash
pip install flask
python app.py
```

Open [http://localhost:5000](http://localhost:5000).

The SQLite database is created automatically on first run.

## How Blockchain Works Here

When a booking is made, the booking details (user, sport, location, time) are hashed using SHA-256 and stored both in the SQLite database and on the blockchain chain. You can visit `/blockchain_demo/<booking_hash>` to inspect any booking's chain entry and verify it hasn't been tampered with.

## Project Structure

```
Sports_Booking_App/
├── app.py              # Flask routes and main logic
├── blockchain.py       # Blockchain implementation
├── database.db         # SQLite database (auto-generated)
├── requirements.txt    # Python dependencies
├── images/             # Sport/venue images
├── static/             # CSS and static files
└── templates/          # HTML pages
    ├── signin.html
    ├── signup.html
    ├── dashboard.html
    ├── booking.html
    ├── coaching.html
    ├── chat.html
    └── blockchain_demo.html
```
