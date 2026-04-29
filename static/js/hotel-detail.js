// Hotel Detail Page Interactions
gsap.registerPlugin(ScrollTrigger);

// 🛏️ Live Availability Updates
function updateAvailability() {
    const checkin = document.getElementById('checkin').value;
    const checkout = document.getElementById('checkout').value;
    const hotelId = '{{ hotel.id }}';
    
    fetch(`/api/hotels/${hotelId}/availability?checkin=${checkin}&checkout=${checkout}`)
        .then(r => r.json())
        .then(data => {
            document.querySelector('.stat-number-large').textContent = data.availability.available_rooms;
            document.querySelector('.price-large').textContent = `$${Math.round(data.availability.price_total)} Total`;
        });
}

document.getElementById('checkin').addEventListener('change', updateAvailability);
document.getElementById('checkout').addEventListener('change', updateAvailability);

// 📝 Booking Form
document.getElementById('bookingForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const formData = {
        hotel_id: '{{ hotel.id }}',
        hotel_name: '{{ hotel.name }}',
        checkin: document.getElementById('checkin').value,
        checkout: document.getElementById('checkout').value,
        guests: document.getElementById('guests').value,
        total: parseFloat(document.querySelector('.price-large').textContent.replace('$', '').replace(' Total', ''))
    };
    
    fetch('/api/booking', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(formData)
    })
    .then(r => r.json())
    .then(data => {
        // Success Animation
        gsap.to('.book-now-btn', {
            scale: 0.95,
            duration: 0.1,
            yoyo: true,
            repeat: 1
        });
        alert(`🎉 Booking Confirmed!\nID: ${data.booking_id}\nWelcome to H&H Luxury!`);
    });
});

// 🖼️ Image Gallery Effect
document.querySelectorAll('.amenity-item').forEach((item, index) => {
    item.style.animationDelay = `${index * 0.1}s`;
});

// Stats Counter
gsap.from('.stat-number-large', {
    textContent: 0,
    duration: 2,
    snap: { textContent: 1 },
    scrollTrigger: { trigger: '.availability-live', start: "top 80%" }
});