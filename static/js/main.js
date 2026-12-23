// ---------- Dark / Light mode ----------
const root = document.documentElement;
const themeBtn = document.getElementById("themeToggle");

function updateIcon() {
    const icon = themeBtn.querySelector("i");
    icon.className = root.getAttribute("data-theme") === "dark"
        ? "bi bi-sun-fill" : "bi bi-moon-stars-fill";
}
updateIcon();

themeBtn.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    localStorage.setItem("theme", next);
    updateIcon();
});

// ---------- Mobile menu ----------
const menuBtn = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");
menuBtn.addEventListener("click", () => navLinks.classList.toggle("open"));
navLinks.querySelectorAll("a").forEach(a =>
    a.addEventListener("click", () => navLinks.classList.remove("open"))
);

// ---------- Navbar shadow + Back to top ----------
const navbar = document.getElementById("navbar");
const backTop = document.getElementById("backTop");
window.addEventListener("scroll", () => {
    navbar.classList.toggle("scrolled", window.scrollY > 20);
    backTop.classList.toggle("show", window.scrollY > 400);
});
backTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

// ---------- Typing effect ----------
const words = ["Django Development", "REST API Design", "Full Stack Web Apps", "Database Architecture"];
const typingEl = document.getElementById("typing");
let w = 0, c = 0, deleting = false;

function type() {
    if (!typingEl) return;
    const word = words[w];
    typingEl.textContent = word.substring(0, c);
    if (!deleting && c < word.length) { c++; setTimeout(type, 90); }
    else if (!deleting) { deleting = true; setTimeout(type, 1400); }
    else if (c > 0) { c--; setTimeout(type, 45); }
    else { deleting = false; w = (w + 1) % words.length; setTimeout(type, 300); }
}
type();

// ---------- Animated counters ----------
const counters = document.querySelectorAll(".counter");
const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = +el.dataset.target;
        let n = 0;
        const step = Math.max(1, Math.ceil(target / 40));
        const timer = setInterval(() => {
            n += step;
            if (n >= target) { n = target; clearInterval(timer); }
            el.textContent = n;
        }, 35);
        obs.unobserve(el);
    });
}, { threshold: 0.5 });
counters.forEach(c => obs.observe(c));

// ---------- Skill bars animation ----------
const bars = document.querySelectorAll(".bar-fill");
const barObs = new IntersectionObserver((entries) => {
    entries.forEach(e => {
        if (e.isIntersecting) {
            e.target.style.width = e.target.dataset.width + "%";
            barObs.unobserve(e.target);
        }
    });
}, { threshold: 0.4 });
bars.forEach(b => barObs.observe(b));