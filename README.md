# FitStream

A real-time fitness data backend + dashboard built with Django, DRF & Channels.

## 🚀 What It Does

- Accepts POST requests from devices / mobile clients with JSON fitness data (steps, heart-rate, etc.)  
- Stores data in a SQLite (or any configured) database  
- Broadcasts live data to an admin dashboard over WebSockets  
- Admin dashboard shows live updates as data comes in  

## 🧰 Tech Stack

- Python & Django  
- Django REST Framework (DRF) — for API ingest endpoints  
- Django Channels + Daphne — for WebSocket real-time updates  
- SQLite (default) — for data storage (can change later)  
- HTML + JavaScript — for admin dashboard UI  

## 📝 Setup (Local Development)

```bash
git clone https://github.com/GirishInTech/fitstream.git
cd fitstream
python -m venv venv
source venv/bin/activate      # or .\\venv\\Scripts\\Activate.ps1 on Windows
pip install -r requirements.txt   # or manually install django, djangorestframework, channels, python-dateutil, daphne
python manage.py migrate
daphne -p 8000 fitstream.asgi:application
