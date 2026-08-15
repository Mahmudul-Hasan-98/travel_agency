# 🌍 Travel Agency Management System

A full-featured web application built with **Python & Django** for managing travel agency operations, including tour package bookings, destination management, user accounts, and customer inquiries.

---

## ✨ Features

- **User Authentication & Profiles:** User registration, login, logout, and profile management (`apps/accounts`).
- **Destinations Showcase:** Browse top travel destinations with rich images and detailed information (`apps/destinations`).
- **Tour Packages:** View featured travel packages, pricing, and itinerary details (`apps/packages`).
- **Booking Management:** Real-time booking system for travel packages with total price calculations and status tracking (`apps/bookings`).
- **Media Gallery:** Visual showcase of past trips and customer experiences (`apps/gallery`).
- **Contact & Inquiries:** Direct inquiry form for customer support (`apps/contacts`).

---

## 🛠️ Tech Stack

* **Backend:** Python 3.10+, Django 4.x/5.x
* **Frontend:** HTML5, CSS3, JavaScript, Bootstrap
* **Database:** SQLite (Development) / PostgreSQL (Production ready)
* **Version Control:** Git, GitHub

---

## 📁 Project Structure

```text
travel_agency_project/
│
├── apps/                    # Custom Django Apps
│   ├── accounts/            # User authentication & user profiles
│   ├── bookings/            # Package booking system
│   ├── contacts/            # Customer inquiries & messages
│   ├── destinations/        # Destination catalog
│   ├── gallery/             # Image gallery & media
│   └── packages/            # Tour packages & pricing
│
├── travel_agency/           # Project Configuration & Settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── initial_data.json        # Fixture file for sample/demo data
├── manage.py                # Django CLI entrypoint
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation