# index.html-ai uruvaakkum script:  python3 build.py
def t(en, ta, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-en="{en}" data-ta="{ta}">{ta}</{tag}>'

treatments = [
 ("varmam","வர்ம சிகிச்சை","Varma Therapy","👐",
  "குறிப்பிட்ட வர்ம புள்ளிகளில் மென்மையான அழுத்தம் கொடுக்கும் சித்த புற சிகிச்சை.","A Siddha external therapy using gentle pressure on specific varmam points.",
  [("கழுத்து வலி","Neck pain"),("முதுகு & இடுப்பு வலி","Back & hip pain"),("மூட்டு வலி","Joint pain"),("தோள்பட்டை பிடிப்பு","Frozen shoulder")]),
 ("couples","வர்ம தம்பதியர் சிகிச்சை","Varma Couple Therapy","🤝",
  "தம்பதியருக்கான ஆலோசனை மற்றும் வர்ம அணுகுமுறை.","Consultation and a varmam-based approach for couples.",
  [("குழந்தையின்மை ஆலோசனை","Infertility consultation"),("ஆண்மைக்குறைவு ஆலோசனை","Men's sexual health consultation"),("உடல் & மன அழுத்தம்","Physical and mental stress")]),
 ("thadaval","சர்வாங்க தடவல் & ஆசன முறை","Full Body Oil Massage & Asana","🧘",
  "மூலிகை எண்ணெய் தடவல் மற்றும் ஆசனப் பயிற்சி.","Herbal oil massage combined with asana practice.",
  [("உடல் இறுக்கம்","Body stiffness"),("தூக்கமின்மை","Poor sleep"),("நரம்பு சார்ந்த வலி","Nerve-related pain")]),
 ("reflex","பாத அழுத்த சிகிச்சை","Foot Reflexology","🦶",
  "பாதத்தின் அழுத்தப் புள்ளிகள் மூலம் தளர்வு தரும் முறை.","A relaxing method working on pressure points of the feet.",
  [("கால் வலி","Leg pain"),("மன அழுத்தம்","Stress"),("தளர்வு","Relaxation")]),
 ("bone","எலும்பு முறிவு கட்டு","Bone Setting","🦴",
  "பாரம்பரிய கட்டு முறை. பெரிய காயங்களுக்கு முதலில் X-ray அவசியம்.","Traditional bandaging. Serious injuries need an X-ray first.",
  [("சிறு எலும்பு முறிவு","Minor fracture"),("சுளுக்கு","Sprain"),("தசை பிசகு","Muscle strain")]),
 ("medicine","சித்த மருந்து","Siddha Medicine","🌿",
  "ஒவ்வொருவரின் உடல்நிலைக்கு ஏற்ப தயாரித்து வழங்கப்படும் சித்த மருந்துகள்.","Siddha medicines prepared according to each person's condition.",
  [("தோல் பிரச்சனை","Skin problems"),("செரிமானம் & அஜீரணம்","Digestion problems"),("மூலம் & பௌத்திரம்","Piles & fistula"),("மாதவிடாய் பிரச்சனை","Menstrual problems"),("தலைமுடி உதிர்வு","Hair fall")]),
]
groups = [
 ("skin","தோல் & முடி","Skin & Hair",[("தோல் அரிப்பு","Itching"),("படை / தேமல்","Fungal patches"),("முகப்பரு","Acne"),("தலைமுடி உதிர்வு","Hair fall"),("பொடுகு","Dandruff")]),
 ("gut","செரிமானம்","Digestion",[("அஜீரணம்","Indigestion"),("வாயுத் தொல்லை","Gas"),("மலச்சிக்கல்","Constipation"),("மூலம்","Piles"),("பௌத்திரம்","Fistula")]),
 ("women","பெண்கள் நலம்","Women's Health",[("ஒழுங்கற்ற மாதவிடாய்","Irregular periods"),("மாதவிடாய் வலி","Period pain"),("குழந்தையின்மை ஆலோசனை","Infertility consultation")]),
 ("men","ஆண்கள் நலம்","Men's Health",[("ஆண்மைக்குறைவு ஆலோசனை","Sexual health consultation"),("குழந்தையின்மை ஆலோசனை","Infertility consultation")]),
 ("pain","வலி & எலும்பு","Pain & Bone",[("மூட்டு வலி","Joint pain"),("முதுகு வலி","Back pain"),("சுளுக்கு","Sprain"),("எலும்பு முறிவு","Fracture")]),
]
faqs = [
 ("முன்பதிவு எப்படி?","How do I book?","கீழே உள்ள படிவத்தை நிரப்பினால் WhatsApp மூலம் செய்தி அனுப்பலாம்.","Fill the form below to send a WhatsApp message."),
 ("ஆங்கில மருந்தை நிறுத்தலாமா?","Can I stop my other medicines?","மருத்துவர் ஆலோசனை இல்லாமல் நிறுத்தக் கூடாது.","Do not stop them without your doctor's advice."),
 ("என் தகவல் பாதுகாப்பானதா?","Is my information safe?","இந்த website உங்கள் தகவலை சேமிப்பதில்லை. WhatsApp-இல் நீங்கள் அனுப்புவது மட்டுமே செல்லும்.","This website stores nothing. Only what you send on WhatsApp is shared."),
]

cards = "".join(f'''
<article class="card reveal" tabindex="0">
  <div class="card-img" style="background-image:url('img/{k}.jpg')"><span class="card-icon">{ic}</span>{t("AI illustration","AI மாதிரிப் படம்","em","ai") if k in ("varmam","bone","couples") else ""}</div>
  <div class="card-body">
    {t(en,ta,"h3")}
    {t(de,dt,"p")}
    <ul class="chips">{"".join(t(e,a,"li") for a,e in ds)}</ul>
    <button class="link book" data-service="{ta}">{t("Book this →","முன்பதிவு →")}</button>
  </div>
</article>''' for k,ta,en,ic,dt,de,ds in treatments)

tabs = "".join(f'<button class="tab{" on" if i==0 else ""}" data-tab="{k}">{t(en,ta)}</button>' for i,(k,ta,en,_) in enumerate(groups))
panels = "".join(f'<ul class="panel{" on" if i==0 else ""}" id="p-{k}">{"".join(t(e,a,"li") for a,e in ds)}</ul>' for i,(k,_,_,ds) in enumerate(groups))
faq = "".join(f'<details class="reveal"><summary>{t(qe,q)}</summary>{t(ae,a,"p")}</details>' for q,qe,a,ae in faqs)
options = "".join(f'<option value="{ta}" data-en="{en}" data-ta="{ta}">{ta}</option>' for _,ta,en,*r in treatments)
marquee = "".join(f"<span>🌿 {ta}</span>" for _,ta,*r in treatments)
nav = "".join(f'<a href="#{h}">{t(e,a)}</a>' for h,a,e in [("about","எங்களைப் பற்றி","About"),("treatments","சிகிச்சைகள்","Treatments"),("body","உடல் வரைபடம்","Body map"),("conditions","பிரச்சனைகள்","Conditions"),("faq","கேள்விகள்","FAQ"),("book","முன்பதிவு","Book")])
steps = "".join(f'<li class="reveal"><b>{n}</b>{t(en,ta,"h3")}{t(de,dt,"p")}</li>' for n,ta,en,dt,de in [
 (1,"முன்பதிவு","Book","WhatsApp அல்லது phone.","WhatsApp or phone."),
 (2,"ஆலோசனை","Consult","நாடி பரிசோதனை & விவரங்கள்.","Pulse check and history."),
 (3,"சிகிச்சை","Treatment","உங்களுக்கு ஏற்ற திட்டம்.","A plan that suits you."),
 (4,"தொடர் கவனிப்பு","Follow-up","உணவு ஆலோசனை & மறு பரிசோதனை.","Diet advice and review.")])

# (key, x, y, ta, en, problems_ta, problems_en, treat_ta, treat_en)
parts = [
 ("head",110,34,"தலை & முடி","Head & Hair","தலைவலி, தலைமுடி உதிர்வு, பொடுகு, தூக்கமின்மை","Headache, hair fall, dandruff, poor sleep","வர்மம், சித்த மருந்து, எண்ணெய் தடவல்","Varmam, Siddha medicine, oil massage"),
 ("neck",110,80,"கழுத்து & தோள்","Neck & Shoulder","கழுத்து வலி, தோள்பட்டை பிடிப்பு","Neck pain, frozen shoulder","வர்ம சிகிச்சை, தடவல்","Varma therapy, massage"),
 ("stomach",110,156,"வயிறு & செரிமானம்","Stomach & Digestion","அஜீரணம், வாயுத் தொல்லை, மலச்சிக்கல்","Indigestion, gas, constipation","சித்த மருந்து, உணவு ஆலோசனை","Siddha medicine, diet advice"),
 ("pelvis",110,205,"இனப்பெருக்க நலம் & மூலம்","Reproductive health & Piles","மாதவிடாய் பிரச்சனை, குழந்தையின்மை, ஆண்மைக்குறைவு, மூலம், பௌத்திரம்","Menstrual problems, infertility, sexual health, piles, fistula","ஆலோசனை, வர்மம், சித்த மருந்து","Consultation, varmam, Siddha medicine"),
 ("arm",50,190,"கை & எலும்பு","Arm & Bones","சுளுக்கு, சிறு எலும்பு முறிவு, தோல் பிரச்சனை","Sprain, minor fracture, skin problems","எலும்புக் கட்டு, சித்த மருந்து","Bone setting, Siddha medicine"),
 ("knee",90,330,"முழங்கால் & மூட்டு","Knee & Joints","மூட்டு வலி, கால் வலி","Joint pain, leg pain","வர்மம், தடவல்","Varmam, massage"),
 ("foot",131,420,"பாதம்","Feet","கால் சோர்வு, மன அழுத்தம்","Tired feet, stress","பாத அழுத்த சிகிச்சை","Foot reflexology"),
]
dots = "".join(f'<g class="dot{" on" if i==0 else ""}" data-part="{k}" tabindex="0" role="button" aria-label="{en}"><circle class="ring" cx="{x}" cy="{y}" r="11"/><circle cx="{x}" cy="{y}" r="7"/></g>' for i,(k,x,y,ta,en,*r) in enumerate(parts))
infos = "".join(f'<div class="info{" on" if i==0 else ""}" id="b-{k}">{t(en,ta,"h3")}{t(pe,pt,"p")}<p class="how">🌿 {t(te,tt)}</p><a class="btn" href="#book">{t("Book","முன்பதிவு")}</a></div>' for i,(k,x,y,ta,en,pt,pe,tt,te) in enumerate(parts))
names = "".join(f'<button class="tab part{" on" if i==0 else ""}" data-part="{k}">{t(en,ta)}</button>' for i,(k,x,y,ta,en,*r) in enumerate(parts))
bodymap = f'''<section id="body">{t("Where does it hurt? Tap a point","எங்கே பிரச்சனை? புள்ளியைத் தொடுங்கள்","h2")}
<div class="tabs">{names}</div>
<div class="bodywrap"><svg viewBox="0 0 220 450" class="figure">
<g fill="#cfe4d4" stroke="#cfe4d4" stroke-linecap="round" stroke-linejoin="round">
<circle cx="110" cy="38" r="27"/><rect x="100" y="60" width="20" height="26" rx="8"/>
<path d="M76 90h68l-8 70 6 62H78l6-62Z" stroke-width="14"/>
<path d="M74 96 52 170 42 236M146 96l22 74 10 66" fill="none" stroke-width="19"/>
<path d="M94 224 90 330 88 414M126 224l4 106 2 84" fill="none" stroke-width="27"/>
<path d="M88 428H72M132 428h16" fill="none" stroke-width="17"/></g>
{dots}</svg><div>{infos}</div></div></section>'''

html = f'''<!DOCTYPE html>
<html lang="ta">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Real details vandha pinbu indha noindex line-ai edukkanum -->
<meta name="robots" content="noindex">
<title>Nalam Varma Siddha Clinic, Chennai | வர்மம், சித்த மருந்து</title>
<meta name="description" content="Nalam Varma Siddha Clinic, Chennai. Dr. V. Agilan, MD (Varma): Varma therapy, foot reflexology, bone setting and Siddha medicine consultation.">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="progress"></div>
<p class="demo">{t("Demo preview: clinic details are not final","மாதிரி பதிப்பு: clinic விவரங்கள் இன்னும் இறுதி செய்யப்படவில்லை")}</p>
<header>
  <a class="logo" href="#top"><img src="logo.svg" alt="" width="44" height="44"><span data-cfg="name"></span></a>
  <nav id="nav">{nav}</nav>
  <button id="lang" aria-label="language">English</button>
  <button id="menu" aria-label="menu">☰</button>
</header>
<main id="top">
<section class="hero">
  <div class="leaves" aria-hidden="true"></div>
  <div class="hero-text">
    {t("Traditional Tamil medicine","பாரம்பரிய தமிழ் மருத்துவம்","p","eyebrow")}
    {t("Siddha care, rooted in nature","இயற்கையோடு இணைந்த சித்த மருத்துவம்","h1")}
    {t("Varmam, foot reflexology, bone setting and Siddha medicines under one roof.","வர்மம், பாத அழுத்தம், எலும்புக் கட்டு, சித்த மருந்து – அனைத்தும் ஒரே இடத்தில்.","p")}
    <div class="actions"><a class="btn" href="#book">{t("Book appointment","முன்பதிவு செய்ய")}</a><a class="btn ghost" data-link="call" href="#">📞 {t("Call now","அழைக்க")}</a></div>
  </div>
</section>
<div class="marquee" aria-hidden="true"><div>{marquee}{marquee}</div></div>
<section id="about" class="split">
  <img class="doc-img reveal" src="img/doctor.jpg" alt="Dr. V. Agilan" width="800" height="1000">
  <div class="reveal">
    {t("About the clinic","எங்களைப் பற்றி","h2")}
    {t("We listen first, check the pulse, and then suggest treatment and food habits suited to you.","முதலில் உங்கள் பிரச்சனையைக் கேட்டு, நாடி பார்த்து, உங்களுக்கு ஏற்ற சிகிச்சையும் உணவு முறையும் பரிந்துரைக்கிறோம்.","p")}
    <p class="doctor"><strong data-cfg="doctor"></strong><br><span data-cfg="degree"></span></p>
  </div>
</section>
<section id="treatments">{t("Our treatments","எங்கள் சிகிச்சைகள்","h2")}<div class="grid">{cards}</div></section>
{bodymap}
<section id="conditions">{t("What we consult for","எதற்கெல்லாம் ஆலோசனை பெறலாம்","h2")}<div class="tabs">{tabs}</div>{panels}</section>
<section>{t("How it works","எப்படி நடக்கும்","h2")}<ol class="steps">{steps}</ol></section>
<section id="faq">{t("Questions","அடிக்கடி கேட்கும் கேள்விகள்","h2")}{faq}</section>
<section id="book" class="split">
  <form id="form" class="reveal">
    {t("Book an appointment","முன்பதிவு","h2")}
    <label>{t("Name","பெயர்")}<input name="name" required></label>
    <label>{t("Phone","தொலைபேசி")}<input name="phone" type="tel" pattern="[0-9]{{10}}" maxlength="10" required></label>
    <label>{t("Treatment","சிகிச்சை")}<select name="service">{options}</select></label>
    <label>{t("Date","தேதி")}<input name="date" type="date" required></label>
    <label>{t("Message","செய்தி")}<textarea name="msg" rows="3"></textarea></label>
    <button class="btn">{t("Send on WhatsApp","WhatsApp-இல் அனுப்பு")}</button>
  </form>
  <div class="reveal contact">
    <figure class="garden"><img src="img/doctor-garden.jpg" alt="Dr. V. Agilan (AI illustration)" width="900" height="600" loading="lazy"><em class="ai" data-en="AI illustration" data-ta="AI மாதிரிப் படம்">AI மாதிரிப் படம்</em></figure>
    {t("Contact","தொடர்புக்கு","h2")}
    <p>📍 <span data-cfg="address"></span></p>
    <p>🕘 <span data-cfg="timing"></span></p>
    <p>📞 <span data-cfg="phoneText"></span></p>
    <a class="btn ghost" data-link="map" href="#" target="_blank" rel="noopener">🗺️ {t("Open in Google Maps","Google Maps-இல் பார்க்க")}</a>
    <div class="social"><a data-link="facebook" href="#" target="_blank" rel="noopener">Facebook</a><a data-link="instagram" href="#" target="_blank" rel="noopener">Instagram</a><a data-link="whatsapp" href="#" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
</section>
</main>
<footer>
  {t("This website is for information only and is not a substitute for medical advice. Results differ from person to person. In an emergency, go to a hospital.","இந்த website தகவலுக்காக மட்டுமே; மருத்துவ ஆலோசனைக்கு மாற்று அல்ல. பலன் நபருக்கு நபர் மாறுபடும். அவசர நிலையில் உடனே மருத்துவமனைக்குச் செல்லவும்.","p")}
  {t("Pictures are AI-generated or AI-enhanced illustrations, including those showing the doctor. They are not photos of real treatments, patients or this clinic.","மருத்துவர் உள்ள படங்கள் உட்பட அனைத்தும் AI மூலம் உருவாக்கப்பட்ட அல்லது மெருகூட்டப்பட்ட படங்கள்; உண்மையான சிகிச்சை, நோயாளிகள் அல்லது clinic படங்கள் அல்ல.","p")}
  <p>© <span id="year"></span> <span data-cfg="name"></span></p>
</footer>
<div class="float"><a data-link="whatsapp" href="#" target="_blank" rel="noopener" aria-label="WhatsApp">💬</a><a data-link="call" href="#" aria-label="Call">📞</a><a href="#top" id="up" aria-label="Top">↑</a></div>
<div id="toast" role="status"></div>
<script src="config.js"></script>
<script src="script.js"></script>
</body>
</html>'''
# version number: pazhaya cache-a browser use pannama irukka
import re
html = re.sub(r"(img/[a-z-]+\.jpg|style\.css|script\.js|config\.js|logo\.svg)", r"\1?v=2", html)
open("index.html","w",encoding="utf-8").write(html)
