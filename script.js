// ─── NAVBAR scroll effect
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 40);
});

// ─── MOBILE MENU
const hamburger = document.getElementById('hamburger');
const navLinks = document.getElementById('navLinks');

hamburger.addEventListener('click', () => {
  navLinks.classList.toggle('open');
});

navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => navLinks.classList.remove('open'));
});

// ─── SCROLL ANIMATIONS (lightweight AOS alternative)
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const el = entry.target;
      const delay = getComputedStyle(el).getPropertyValue('--delay') || '0s';
      setTimeout(() => {
        el.classList.add('aos-animate');
      }, parseFloat(delay) * 1000);
      observer.unobserve(el);
    }
  });
}, { threshold: 0.12 });

document.querySelectorAll('[data-aos]').forEach(el => observer.observe(el));

// ─── SMOOTH active nav highlight
const sections = document.querySelectorAll('section[id]');
const navItems = document.querySelectorAll('.nav-links a');

window.addEventListener('scroll', () => {
  let current = '';
  sections.forEach(section => {
    if (window.scrollY >= section.offsetTop - 120) {
      current = section.getAttribute('id');
    }
  });
  navItems.forEach(a => {
    a.style.color = '';
    if (a.getAttribute('href') === '#' + current) {
      a.style.color = 'var(--primary)';
    }
  });
});

// ─── ADD button micro-interaction
document.querySelectorAll('.btn-add').forEach(btn => {
  btn.addEventListener('click', function () {
    const orig = this.textContent;
    this.textContent = '✓ Added!';
    this.style.background = 'linear-gradient(135deg,#2d6a4f,#52b788)';
    setTimeout(() => {
      this.textContent = orig;
      this.style.background = '';
    }, 1500);
  });
});
