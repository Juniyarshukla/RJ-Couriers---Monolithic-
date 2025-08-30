# RJCouriers — Monolithic Flask App

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
flask run --port 5000
```
Open http://localhost:5000

## Features
- Create shipment, list, update status
- Track by tracking number
- SQLite via SQLAlchemy
- Templated UI with a simple navbar

## Screenshots to capture (for your README)
- Home
- Create Shipment (after creating, showing the tracking number)
- Track result
- Shipments list
- Update Status
