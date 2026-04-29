// GSAP Registration
gsap.registerPlugin(ScrollTrigger);

// 🎬 Enhanced Typing Effect
const heroTitle = document.querySelector('.hero-title');
const originalText = heroTitle.getAttribute('data-text');
heroTitle.textContent = '';

let i = 0;
function typeWriter() {
    if (i < originalText.length) {
        heroTitle.textContent += originalText.charAt(i);
        i++;
        setTimeout(typeWriter, 100);
    } else {
        heroTitle.style.borderRight = 'none';
    }
}
setTimeout(typeWriter, 500);

// 🌟 Staggered Animations
gsap.from(".stagger-item", {
    duration: 1,
    y: 50,
    opacity: 0,
    stagger: 0.15,
    ease: "power3.out",
    scrollTrigger: { trigger: "#hotels", start: "top 80%" }
});

ScrollTrigger.create({
    trigger: "#hotels",
    start: "top 90%",
    onEnter: () => {
        document.querySelector('.stagger-section').classList.add('animate');
        document.querySelector('.section-header').classList.add('animate');
    }
});

// 🏨 Hotel Card Interactions
document.querySelectorAll('.hotel-card').forEach((card, index) => {
    card.addEventListener('mouseenter', () => {
        gsap.to(card, { scale: 1.02, y: -20, duration: 0.4, ease: "back.out(1.7)" });
    });
    card.addEventListener('mouseleave', () => {
        gsap.to(card, { scale: 1, y: 0, duration: 0.3, ease: "power2.out" });
    });
});

// 🎯 3D Skill Tags
document.querySelectorAll('.skill-tag').forEach(tag => {
    tag.addEventListener('mousemove', (e) => {
        const rect = tag.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        gsap.to(tag, {
            rotateX: (y / rect.height - 0.5) * 20,
            rotateY: (x / rect.width - 0.5) * 20,
            transformPerspective: 500,
            duration: 0.3
        });
    });
    tag.addEventListener('mouseleave', () => {
        gsap.to(tag, { rotateX: 0, rotateY: 0, duration: 0.5 });
    });
});

// 📱 Scroll-to-Top
const scrollTopBtn = document.getElementById('scrollTop');
window.addEventListener('scroll', () => {
    scrollTopBtn.classList.toggle('show', window.scrollY > 300);
});
scrollTopBtn.addEventListener('click', () => {
    gsap.to(window, { duration: 1, scrollTo: 0 });
});

// 🔍 Live Search
document.getElementById('searchInput').addEventListener('input', function(e) {
    const query = e.target.value.toLowerCase();
    document.querySelectorAll('.stagger-item').forEach(item => {
        const hotelName = item.querySelector('.hotel-title').textContent.toLowerCase();
        item.style.display = hotelName.includes(query) || query === '' ? 'block' : 'none';
    });
});

// 🖼️ Image Fade In
document.querySelectorAll('.hotel-image').forEach(img => {
    img.addEventListener('load', function() {
        this.style.opacity = '1';
    });
    img.style.opacity = '0';
    img.style.transition = 'opacity 0.6s ease';
});

// 🌌 Parallax
window.addEventListener('scroll', () => {
    const parallax = document.querySelector('.parallax');  
    const scrollPosition = window.scrollY;        
    parallax.style.transform = `translateY(${scrollPosition * 0.5}px)`; 
});     