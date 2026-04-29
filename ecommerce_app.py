# app.py - H&H Luxury Hotel Booking Platform
from flask import Flask, render_template, request, jsonify, session
import folium
from folium import plugins
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import requests
import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import json
import uuid
import os

app = Flask(__name__)
app.secret_key = 'H&H-Luxury-Secret-2024'

fake = Faker()

# H&H Global 5-Star Hotel Database (Real-time Simulation)
H_AND_H_HOTELS = {
    "global": [
        {
            "id": "HH001", 
            "name": "H&H Burj Al Arab", 
            "city": "Dubai", 
            "country": "UAE",
            "lat": 25.1413, 
            "lng": 55.1853, 
            "stars": 5, 
            "price_night": 850,
            "image": "https://images.unsplash.com/photo-1571896349842-33c89424de2b?w=800&h=500&fit=crop",
            "amenities": ["Private Beach", "Helipad", "Gold Restaurant"],
            "stats": {
                "reviews": 2847,
                "rating": 4.9,
                "booked": 12750,
                "likes": 45620
            },
            "reviews": [
                {"user": "Sarah K.", "rating": 5, "comment": "Unbelievable luxury! The helipad dinner was magical ✨"},
                {"user": "Michael R.", "rating": 5, "comment": "Best hotel experience of my life. Worth every penny!"},
                {"user": "Aisha M.", "rating": 4.8, "comment": "Gold restaurant is 10/10. Service perfection."}
            ]
        },
        {
            "id": "HH002", 
            "name": "H&H Ritz Paris", 
            "city": "Paris", 
            "country": "France",
            "lat": 48.8696, 
            "lng": 2.3070, 
            "stars": 5, 
            "price_night": 1200,
            "image": "https://images.unsplash.com/photo-1578683015141-7384e3589c8f?w=800&h=500&fit=crop",
            "amenities": ["Eiffel View", "Spa", "Michelin Star"],
            "stats": {
                "reviews": 3921,
                "rating": 4.8,
                "booked": 18430,
                "likes": 67340
            },
            "reviews": [
                {"user": "Emma L.", "rating": 5, "comment": "Eiffel Tower view from suite = priceless! 😍"},
                {"user": "David B.", "rating": 4.9, "comment": "Michelin dining was extraordinary."},
                {"user": "Sophie P.", "rating": 4.7, "comment": "Spa treatments are world-class."}
            ]
        },
        {
            "id": "HH003", 
            "name": "H&H Four Seasons Maldives", 
            "city": "Maldives", 
            "country": "Maldives",
            "lat": 4.1755, 
            "lng": 73.5093, 
            "stars": 5, 
            "price_night": 2200,
            "image": "https://images.unsplash.com/photo-1578683015141-7384e3589c8f?w=800&h=500&fit=crop",
            "amenities": ["Overwater Villa", "Private Pool", "Diving"],
            "stats": {
                "reviews": 1892,
                "rating": 4.9,
                "booked": 8430,
                "likes": 32100
            },
            "reviews": [
                {"user": "James T.", "rating": 5, "comment": "Overwater villa is a dream! 🌊"},
                {"user": "Lisa M.", "rating": 4.9, "comment": "Diving here is unmatched."},
                {"user": "Robert K.", "rating": 4.8, "comment": "Private pool is perfect for relaxation."}
            ]
        },
        {
            "id": "HH004", 
            "name": "H&H Mandarin Oriental Tokyo", 
            "city": "Tokyo", 
           "country": "Japan",
            "lat": 35.6895, "lng": 139.6917, "stars": 5, "price_night": 950,
            "image": "https://images.unsplash.com/photo-1578683015141-7384e3589c8f?w=800&h=500&fit=crop",
           "amenities": ["Sushi Chef", "Onsen", "Tokyo Tower View"], 
           "stats": {
                "reviews": 2167,
                "rating": 4.3,
                "booked": 8825,
                "likes": 40107
            },
            "reviews": [
                {"user": "Cora T.", "rating": 5, "comment": "Sushi chef experience was unforgettable! 🍣"},
                {"user": "Emily M.", "rating": 4.9, "comment": "Onsen was pure bliss after a day of exploring Tokyo."},
                {"user": "Kevin L.", "rating": 4.8, "comment": "Tokyo Tower view from the room is stunning at night!"}
            ]
        },
        
        {"id": "HH005", "name": "H&H St. Regis Bora Bora", "city": "Bora Bora", "country": "French Polynesia",
         "lat": -16.5004, "lng": -151.7415, "stars": 5, "price_night": 1800,
        "image": "https://images.unsplash.com/photo-1578683015141-7384e3589c8f?w=800&h=500&fit=crop",
        "amenities": ["Overwater Bungalow", "Lagoon", "Shark Feeding"],
        "stats": {
                 "reviews": 1938,
                 "rating": 4.5,
                 "booked": 27430,
                 "likes": 21500
                },
                "reviews": [
                 {"user": "Gianna G.", "rating": 5, "comment": "Overwater Bungalow is a dream!"},
                 {"user": " Alyssa R.", "rating": 4.9, "comment": "Lagoon is crystal clear and perfect for snorkeling."},
                 {"user": "Mary S.", "rating": 4.8, "comment": "Shark feeding experience was thrilling and safe!"}
                ]
        },    
        
        {"id": "HH006", "name": "H&H Plaza NYC", "city": "New York", "country": "USA",
         "lat": 40.7624, "lng": -73.9789, "stars": 5, "price_night": 1100,
        "image": "https://images.unsplash.com/photo-1578683015141-7384e3589c8f?w=800&h=500&fit=crop",
        "amenities": ["Central Park View", "Rooftop Bar", "Spa"], 
        "stats": {
                 "reviews": 3781,
                 "rating": 4.9,
                 "booked": 15230,
                 "likes": 43560
                },
                "reviews": [
                    {"user": "Nova F.", "rating": 5, "comment": "Central Park view is breathtaking!🌳"},
                    {"user": "Liam S.", "rating": 4.9, "comment": "Rooftop Bar has the best cocktails in the city."},
                    {"user": "Ryley J.", "rating": 4.8, "comment": "Spa treatment was incredibly relaxing."}
                ]
        }
    ]
}

# Real-time Availability Engine
def get_real_time_availability(hotel_id, checkin, checkout):
    """Simulate real-time room availability"""
    nights = (datetime.strptime(checkout, '%Y-%m-%d') - 
              datetime.strptime(checkin, '%Y-%m-%d')).days
    
    base_rooms = np.random.randint(15, 35)
    booked = np.random.randint(0, base_rooms)
    available = base_rooms - booked
    
    return {
        "total_rooms": base_rooms,
        "booked_rooms": booked,
        "available_rooms": available,
        "occupancy": round((booked/base_rooms)*100, 1),
        "price_total": available * [h for h in H_AND_H_HOTELS["global"] if h["id"] == hotel_id][0]["price_night"] * nights
    }

# Routes
@app.route('/')
def home():
    return render_template('index.html', hotels=H_AND_H_HOTELS["global"])

@app.route('/api/hotels/search')
def search_hotels():
    """Search hotels by city/country"""
    query = request.args.get('q', '').lower()
    filtered = [h for h in H_AND_H_HOTELS["global"] 
                if query in h['city'].lower() or query in h['country'].lower()]
    return jsonify(filtered)

@app.route('/api/hotels/<hotel_id>/availability')
def hotel_availability(hotel_id):
    """Real-time availability check"""
    checkin = request.args.get('checkin', (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'))
    checkout = request.args.get('checkout', (datetime.now() + timedelta(days=10)).strftime('%Y-%m-%d'))
    
    hotel = next((h for h in H_AND_H_HOTELS["global"] if h["id"] == hotel_id), None)
    if not hotel:
        return jsonify({"error": "Hotel not found"}), 404
    
    availability = get_real_time_availability(hotel_id, checkin, checkout)
    
    return jsonify({
        "hotel": hotel,
        "availability": availability,
        "checkin": checkin,
        "checkout": checkout
    })

@app.route('/api/booking', methods=['POST'])
def create_booking():
    """Process booking"""
    data = request.json
    booking_id = str(uuid.uuid4())[:8].upper()
    
    return jsonify({
        "booking_id": booking_id,
        "status": "confirmed",
        "total": data['total'],
        "hotel": data['hotel_name'],
        "checkin": data['checkin'],
        "checkout": data['checkout'],
        "message": "Welcome to H&H Luxury! Your booking is confirmed."
    })

@app.route('/hotel/<hotel_id>')
def hotel_detail(hotel_id):
    hotel = next((h for h in H_AND_H_HOTELS["global"] if h["id"] == hotel_id), None)
    if not hotel:
        return "Hotel not found", 404
    
    # Create interactive Google Maps-like map
    m = folium.Map(location=[hotel['lat'], hotel['lng']], zoom_start=15)
    folium.Marker(
        [hotel['lat'], hotel['lng']],
        popup=f"<b>{hotel['name']}</b><br>⭐ {hotel['stars']} Stars<br>${hotel['price_night']}/night",
        tooltip=hotel['name'],
        icon=folium.Icon(color='gold', icon='hotel')
    ).add_to(m)
    
    # Save map
    map_html = m._repr_html_()
    
    return render_template('hotel_detail.html', 
                         hotel=hotel, 
                         map_html=map_html,
                         availability=get_real_time_availability(hotel_id, 
                            (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'),
                            (datetime.now() + timedelta(days=10)).strftime('%Y-%m-%d')))

if __name__ == '__main__':
    print("🌟 H&H Luxury Hotel Booking Platform Starting...")
    print("🌍 Visit: http://localhost:5000")
    app.run(debug=True, port=5000)