const $ = s => document.querySelector(s);
const $$ = s => document.querySelectorAll(s);
let lang = "ta";

// config values page-la podu
$$("[data-cfg]").forEach(el => el.textContent = CLINIC[el.dataset.cfg] || (el.dataset.cfg === "phoneText" ? CLINIC.phone || "எண் விரைவில்" : ""));

function toast(msg) {
  const box = $("#toast");
  box.textContent = msg;
  box.classList.add("show");
  clearTimeout(box.timer);
  box.timer = setTimeout(() => box.classList.remove("show"), 3000);
}
const soon = () => toast(lang === "ta" ? "இந்த விவரம் விரைவில் சேர்க்கப்படும்" : "Coming soon");

const links = {
  call: CLINIC.phone && "tel:+91" + CLINIC.phone,
  whatsapp: CLINIC.whatsapp && "https://wa.me/" + CLINIC.whatsapp,
  map: CLINIC.map, facebook: CLINIC.facebook, instagram: CLINIC.instagram
};
$$("[data-link]").forEach(a => {
  const url = links[a.dataset.link];
  if (url) a.href = url;
  else a.addEventListener("click", e => { e.preventDefault(); soon(); });
});

$("#lang").addEventListener("click", () => {
  lang = lang === "ta" ? "en" : "ta";
  document.documentElement.lang = lang;
  $$("[data-en]").forEach(el => el.textContent = el.dataset[lang]);
  $("#lang").textContent = lang === "ta" ? "English" : "தமிழ்";
});

$("#menu").addEventListener("click", () => $("#nav").classList.toggle("open"));
$$("#nav a").forEach(a => a.addEventListener("click", () => $("#nav").classList.remove("open")));

$$(".tab[data-tab]").forEach(tab => tab.addEventListener("click", () => {
  $$(".tab[data-tab], .panel").forEach(el => el.classList.remove("on"));
  tab.classList.add("on");
  $("#p-" + tab.dataset.tab).classList.add("on");
}));

$$(".book").forEach(btn => btn.addEventListener("click", () => {
  $("#form").service.value = btn.dataset.service;
  $("#book").scrollIntoView({ behavior: "smooth" });
}));

const today = new Date();
$("#form").date.min = new Date(today - today.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
$("#year").textContent = today.getFullYear();

$("#form").addEventListener("submit", e => {
  e.preventDefault();
  if (!CLINIC.whatsapp) return soon();
  const f = e.target;
  const text = `Appointment\nName: ${f.elements.name.value}\nPhone: ${f.phone.value}\nTreatment: ${f.service.value}\nDate: ${f.date.value}\n${f.msg.value}`;
  window.open(`https://wa.me/${CLINIC.whatsapp}?text=${encodeURIComponent(text)}`, "_blank", "noopener");
});

// scroll animation
const seen = new IntersectionObserver(list => list.forEach(x => {
  if (x.isIntersecting) { x.target.classList.add("in"); seen.unobserve(x.target); }
}), { threshold: 0.12 });
$$(".reveal").forEach(el => seen.observe(el));

addEventListener("scroll", () => {
  const max = document.documentElement.scrollHeight - innerHeight;
  $("#progress").style.width = (scrollY / max) * 100 + "%";
});

// card 3D tilt
$$(".card").forEach(card => {
  card.addEventListener("pointermove", e => {
    if (e.pointerType !== "mouse") return;
    const r = card.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width - 0.5;
    const y = (e.clientY - r.top) / r.height - 0.5;
    card.style.transform = `perspective(800px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateY(-6px)`;
  });
  card.addEventListener("pointerleave", () => card.style.transform = "");
});

// floating leaves
for (let i = 0; i < 14; i++) {
  const leaf = document.createElement("i");
  leaf.textContent = "🍃";
  leaf.style.left = Math.random() * 100 + "%";
  leaf.style.animationDelay = -Math.random() * 12 + "s";
  leaf.style.animationDuration = 9 + Math.random() * 9 + "s";
  $(".leaves").append(leaf);
}

// body map: dot or button click -> show that part
function showPart(part) {
  $$(".dot, .part").forEach(el => el.classList.toggle("on", el.dataset.part === part));
  $$(".info").forEach(el => el.classList.toggle("on", el.id === "b-" + part));
}
$$(".dot, .part").forEach(el => {
  el.addEventListener("click", () => showPart(el.dataset.part));
  el.addEventListener("keydown", e => { if (e.key === "Enter") showPart(el.dataset.part); });
});
