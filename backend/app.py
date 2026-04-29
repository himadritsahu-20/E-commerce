from flask import Flask, jsonify, request, render_template, redirect, url_for
from models import db, User, Hotel, Booking, Review
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from datetime import datetime
import os

app = Flask(__name__)
app.config.from_object('config.Config')

# Initialize extensions
db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Create database tables
with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# =========================
# User registration/login
# =========================

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Change validation as per your requirements
        if User.query.filter_by(username=username).first():
            return 'Username already exists!'
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        new_user = User(username=username, password=hashed_password)  # Hash password in production!
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html')  # Create this template

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        # password hash verification in production!
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('home'))
        else:
            return 'Invalid credentials!'
    return render_template('login.html')  # Create this template

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

# =========================
# Home route
# =========================

@app.route('/')
def home():
    hotels = Hotel.query.all()
    return render_template('index.html', hotels=hotels)  # Create index.html

@app.route('/services')
def list_services():
    from models import Service  # Make sure Service model is imported
    
    query = Service.query

    # Get min and max price from request args
    min_price = request.args.get('min_price')
    max_price = request.args.get('max_price')

    # Apply filters if provided
    if min_price:
        try:
            query = query.filter(Service.price >= float(min_price))
        except ValueError:
            pass  # Handle invalid input gracefully
    if max_price:
        try:
            query = query.filter(Service.price <= float(max_price))
        except ValueError:
            pass

    services = query.all()
    return render_template('services.html', services=services)
# =========================
# Hotel CRUD (Customize as needed)
# =========================

@app.route('/api/hotels', methods=['GET'])
def get_hotels():
    hotels = Hotel.query.all()
    result = []
    for hotel in hotels:
        result.append({
            'id': hotel.id,
            'name': hotel.name,
            'address': hotel.address,
            'description': hotel.description,
            'price_per_night': hotel.price_per_night,
            'rating': hotel.rating,
            'image_url': hotel.image_url,
            'amenities': hotel.amenities
        })
    return jsonify(result)

# =========================
# Booking endpoints
# =========================

@app.route('/api/bookings', methods=['POST'])
@login_required
def create_booking():
    data = request.json
    # Validate data
    hotel_id = data.get('hotel_id')
    check_in_str = data.get('check_in')
    check_out_str = data.get('check_out')
    total_price = data.get('total_price')

    # Parse dates
    check_in = datetime.strptime(check_in_str, '%Y-%m-%d').date()
    check_out = datetime.strptime(check_out_str, '%Y-%m-%d').date()

    new_booking = Booking(
        user_id=current_user.id,
        hotel_id=hotel_id,
        check_in=check_in,
        check_out=check_out,
        total_price=total_price,
        status='Confirmed'
    )
    db.session.add(new_booking)
    db.session.commit()

    return jsonify({
        'message': 'Booking confirmed!',
        'booking_id': new_booking.id
    })

# =========================
# Review endpoints
# =========================

@app.route('/api/reviews', methods=['POST'])
@login_required
def add_review():
    data = request.json
    hotel_id = data.get('hotel_id')
    rating = data.get('rating')
    review_text = data.get('review_text')

    new_review = Review(
        user_id=current_user.id,
        hotel_id=hotel_id,
        rating=rating,
        review_text=review_text
    )
    db.session.add(new_review)
    db.session.commit()

    return jsonify({'message': 'Review added!'})


# =========================
# Run the app
# =========================

if __name__ == '__main__':
    app.run(debug=True)