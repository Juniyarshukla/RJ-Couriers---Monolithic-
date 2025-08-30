from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import random, string
from datetime import datetime

# ----- Flask App Setup -----
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///rjcouriers.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ----- Database Model -----
class Shipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tracking_number = db.Column(db.String(10), unique=True, nullable=False)
    sender = db.Column(db.String(100), nullable=False)
    receiver = db.Column(db.String(100), nullable=False)
    origin = db.Column(db.String(100), nullable=False)
    destination = db.Column(db.String(100), nullable=False)
    weight = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default="Created")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ----- Create DB tables -----
with app.app_context():
    db.create_all()

# ----- Routes -----
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/create', methods=['GET', 'POST'])
def create_shipment():
    if request.method == 'POST':
        tracking_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        shipment = Shipment(
            tracking_number=tracking_number,
            sender=request.form['sender'],
            receiver=request.form['receiver'],
            origin=request.form['origin'],
            destination=request.form['destination'],
            weight=float(request.form['weight'])
        )
        db.session.add(shipment)
        db.session.commit()
        return redirect(url_for('list_shipments'))
    return render_template('create.html')

@app.route('/shipments')
def list_shipments():
    shipments = Shipment.query.all()
    return render_template('shipments.html', shipments=shipments)

@app.route('/track', methods=['GET', 'POST'])
def track():
    shipment = None
    if request.method == 'POST':
        tn = request.form['tracking_number']
        shipment = Shipment.query.filter_by(tracking_number=tn).first()
    return render_template('track.html', shipment=shipment)

@app.route('/update/<tracking_number>', methods=['GET', 'POST'])
def update_status(tracking_number):
    shipment = Shipment.query.filter_by(tracking_number=tracking_number).first()
    if not shipment:
        return "Shipment not found"
    if request.method == 'POST':
        shipment.status = request.form['status']
        db.session.commit()
        return redirect(url_for('list_shipments'))
    return render_template('update.html', shipment=shipment)

# ----- Run Server -----
if __name__ == '__main__':
    app.run(debug=True, port=5000)
