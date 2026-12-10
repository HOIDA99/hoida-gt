#!/usr/bin/env python3
"""Generates the Senjin Drive landing page in English, Polish, Hebrew, Japanese and Chinese.

Edit CONFIG, CARS, SERVICES or the TEXT dictionaries, then run:
    python3 build.py
Output goes to ./site (upload the whole folder to the host).
"""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts_intl import ADD, TEXT_INTL

CONFIG = {
    "brand": "HOIDA.GT",
    "wordmark": "HOIDA.GT",             # shown next to the H monogram in the header
    "domain": "https://gt.hoida.eu",
    "email": "gt@hoida.eu",             # public contact shown on the page
    "ops_email": "ops@hoida.eu",        # where booking requests are delivered (set as the Formspree recipient)
    # Create a free form at formspree.io with ops@hoida.eu as the recipient,
    # then paste its endpoint here. Until then the form runs in preview mode.
    "form_endpoint": "https://formspree.io/f/YOUR_FORM_ID",
    "company": "SENJIN VENTURE CAPITAL sp. z o.o.",
    "whatsapp": "https://wa.me/48XXXXXXXXX",   # put the real number here
    "line": "https://line.me/ti/p/YOUR_LINE_ID",  # Japanese page
    "wechat_id": "YOUR_WECHAT_ID",                # Chinese page; QR image goes in img/wechat-qr.png
    "luggage_car": [35, 150],                   # M4 trailing luggage car add-on, EUR / PLN
}

# Photos: drop files into site/img/ with these names. Until then a typographic tile shows.
CARS = {
    "m4":   {"name": "BMW M4 Competition xDrive", "code": "G82",  "img": "m4.jpg",    "max_pax": 3, "swatch": "#1f4c9a"},
    "m3":   {"name": "BMW M3 Competition RWD",    "code": "G80",  "img": "m3.jpg",    "max_pax": 3, "swatch": "#c8102e"},
    "fl5":  {"name": "Honda Civic Type R",        "code": "FL5",  "img": "fl5.jpg",   "max_pax": 3, "swatch": "#f3f2ee"},
    "fd":   {"name": "Mazda RX-7",                "code": "FD3S", "img": "fd.jpg",    "max_pax": 1, "swatch": "#f0c419"},
    "s2k":  {"name": "Honda S2000",               "code": "AP1",  "img": "s2000.jpg", "max_pax": 1, "swatch": "#0a0a0a"},
    "jcw":  {"name": "MINI John Cooper Works XL", "code": "F66",  "img": "jcw.jpg",   "max_pax": 2, "swatch": "#0a0a0a"},
}

# Gross prices [EUR, PLN], VAT included. Order of cars inside each service = display order.
SERVICES = [
    {"id": "airport", "prices": {"jcw": [95, 420], "fl5": [115, 490], "m4": [160, 690], "m3": [170, 750]}},
    {"id": "hero",    "prices": {"s2k": [180, 790], "fd": [215, 950]}},
    {"id": "zakopane","prices": {"jcw": [315, 1390], "fl5": [385, 1690], "m4": [495, 2190], "m3": [520, 2290]}},
    {"id": "hourly",  "prices": {"jcw": [195, 850], "fl5": [225, 990], "m4": [315, 1390], "m3": [340, 1490]}},
    {"id": "cruise",  "prices": {"s2k": [205, 890], "fd": [270, 1190]}},
    {"id": "wedding", "prices": {"jcw": [250, 1090], "fl5": [295, 1290], "m4": [385, 1690], "m3": [430, 1890], "s2k": [340, 1490], "fd": [450, 1990]}},
    {"id": "auschwitz","prices": {"jcw": [270, 1190], "fl5": [315, 1390], "m4": [405, 1790], "m3": [430, 1890]}},
    {"id": "intercity","prices": {}, "custom": ["jcw", "fl5", "m4", "m3"]},
]

TEXT = {
"pl": {
    "html_lang": "pl",
    "title": "Transfer samochodem sportowym Kraków | Lotnisko KRK, ślub, Zakopane",
    "description": "Transfery z lotniska Kraków Balice, auta do ślubu i prywatne przejazdy w BMW M3, BMW M4, MINI JCW, Hondzie Civic Type R, S2000 i Mazdzie RX-7. Stała cena z góry, płatność bezgotówkowa.",
    "nav_fleet": "Flota", "nav_services": "Usługi i ceny", "nav_quote": "Zarezerwuj",
    "badge": "Kraków · Lotnisko KRK · Zakopane",
    "h1": "Kraków, samochodem sportowym.",
    "lead": "Transfery z lotniska, śluby i prywatne przejazdy w BMW M3, BMW M4, MINI JCW, Hondzie Civic Type R, S2000 i Mazdzie RX-7. Prywatna flota z dedykowanym kierowcą, zero podwykonawców.",
    "cta": "Zarezerwuj termin",
    "cta2": "Zobacz ceny",
    "pick": "Sprawdź dostępność",
    "facts": ["Stała cena podana z góry", "Odbiór w hali przylotów KRK", "Płatność bezgotówkowa, faktura VAT"],
    "fleet_h": "Flota",
    "fleet_sub": "Sześć samochodów, każdy do innego zadania.",
    "car_notes": {
        "jcw": ["Midnight Black", "1–2 pasażerów · bagaż podręczny lub 1 średnia walizka", "Transfery, Zakopane, miasto i wydarzenia"],
        "m4":  ["San Marino Blue", "1–2 pasażerów z bagażem · napęd AWD (idealne na Zakopane)", "Transfery, Zakopane, śluby"],
        "m3":  ["Toronto Red", "Do 3 pasażerów z pełnym bagażem · sedan 4-drzwiowy, pakiet M Performance Carbon", "Transfery, Zakopane, śluby"],
        "fl5": ["Championship White", "Do 3 pasażerów z pełnym bagażem (4 drzwi, duży bagażnik)", "Transfery, Zakopane, śluby"],
        "s2k": ["Czarny", "1 pasażer · wolnossące 9 000 obr./min", "VIP JDM Pickup, JDM Experience, śluby"],
        "fd":  ["Żółty", "1 pasażer · ikona JDM", "VIP JDM Pickup, JDM Experience, śluby"],
    },
    "services_h": "Usługi i ceny",
    "services_sub": "Ceny brutto, z VAT. Stała cena bez taksometru.",
    "from": "od", "currency": "zł",
    "services": {
        "airport": ["Transfer lotnisko KRK", "Lotnisko Kraków Balice do Krakowa lub z Krakowa na lotnisko. Odbiór w hali przylotów."],
        "hero":    ["VIP JDM Pickup · Lotnisko KRK", "Pasażer jedzie S2000 lub RX-7, a bagaż osobnym samochodem towarzyszącym."],
        "zakopane":["Kraków / KRK → Zakopane", "Przejazd w jedną stronę, od drzwi do drzwi."],
        "hourly":  ["Kierowca na godziny", "3 godziny i do 100 km, na spotkania, kolację lub miasto."],
        "cruise":  ["JDM Experience · 2h z kierowcą", "2 godziny i do 60 km jako pasażer w kultowym japońskim aucie."],
        "wedding": ["Ślub i wydarzenia", "4 godziny. MINI, Civic, M4 i M3 do 80 km; S2000 i RX-7 do 60 km."],
    },
    "how_h": "Jak to działa",
    "how": [
        ["Wybór", "Wybierz samochód, usługę i termin. Stała cena z góry."],
        ["Potwierdzenie i płatność", "Potwierdzamy dostępność i wysyłamy link do płatności bezgotówkowej (karta, BLIK, przelew, faktura VAT)."],
        ["Odbiór", "Kierowca czeka pod Twoim adresem lub w hali przylotów lotniska KRK."],
    ],
    "form_h": "Zarezerwuj termin",
    "form_sub": "Sprawdź dostępność i zarezerwuj termin. Potwierdzamy szybko i wysyłamy link do płatności bezgotówkowej.",
    "partner": "Hotele, concierge i agencje eventowe: dedykowana obsługa partnerska.",
    "f_service": "Usługa", "f_car": "Samochód", "f_date": "Data", "f_time": "Godzina",
    "f_from": "Skąd", "f_to": "Dokąd", "f_pax": "Pasażerowie", "f_bags": "Bagaż",
    "f_flight": "Numer lotu",
    "f_name": "Imię i nazwisko", "f_email": "E-mail", "f_phone": "Telefon / WhatsApp", "f_notes": "Uwagi",
    "f_choose": "Wybierz",
    "f_from_ph": "np. Lotnisko KRK Balice", "f_to_ph": "np. hotel, Stare Miasto", "f_flight_ph": "np. LO3901",
    "date_note": "Standardowo min. 24h wyprzedzenia. Na dziś napisz na {wa}.",
    "bags": ["Bez bagażu", "Tylko podręczny", "1 duża walizka", "2 duże walizki", "Więcej"],
    "price_label": "Cena", "price_note": "brutto, z VAT",
    "hero_bag_note": "Bagaż jedzie osobnym samochodem towarzyszącym.",
    "pax_notes": {
        "jcw": "1–2 pasażerów z bagażem podręcznym lub 1 średnią walizką.",
        "m4": "1–2 pasażerów z bagażem. Przy 3 pasażerach bez dużych walizek.",
        "m3": "Do 3 pasażerów z pełnym bagażem (sedan 4-drzwiowy).",
        "fl5": "Do 3 pasażerów z pełnym bagażem.",
        "s2k": "Ten samochód zabiera 1 pasażera.",
        "fd": "Ten samochód zabiera 1 pasażera.",
    },
    "upsell": "Dużo bagażu? Dodaj osobne auto na bagaż",
    "zakopane_bags": "Przy dużym bagażu do Zakopanego wybierz BMW M3 lub Civic Type R albo napisz na WhatsApp po wycenę auta towarzyszącego.",
    "zakopane_m3": "M3 RWD jeździ w suchych warunkach; na zimową trasę w góry polecamy M4 Competition xDrive (AWD).",
    "consent": "Wyrażam zgodę na przetwarzanie moich danych przez {company} z siedzibą w Krakowie w celu obsługi tej rezerwacji. Administratorem danych jest {company}, kontakt: {email}.",
    "submit": "Zarezerwuj",
    "sending": "Wysyłanie...",
    "ok_h": "Dziękujemy.",
    "ok_p": "Prośba o rezerwację dotarła. Wkrótce odpiszemy z potwierdzeniem i danymi do płatności.",
    "err": "Nie udało się wysłać. Napisz na {email} lub WhatsApp.",
    "preview": "(Podgląd: formularz nie jest jeszcze podłączony.)",
    "footer": "{company}, Kraków.",
    "switch": "EN", "switch_href": "../en/",
},
"en": {
    "html_lang": "en",
    "title": "Sports Car Chauffeur Kraków | KRK Airport Transfer, Weddings, Zakopane",
    "description": "Kraków Balice airport transfers, wedding cars and private drives in a BMW M3, BMW M4, MINI JCW, Honda Civic Type R, S2000 and Mazda RX-7. Fixed price upfront, cashless payment.",
    "nav_fleet": "Fleet", "nav_services": "Services and prices", "nav_quote": "Book",
    "badge": "Kraków · KRK Airport · Zakopane",
    "h1": "Kraków, by sports car.",
    "lead": "Airport transfers, weddings and private drives in a BMW M3, BMW M4, MINI JCW, Honda Civic Type R, S2000 and Mazda RX-7. Private enthusiast fleet with dedicated in-house drivers, never outsourced.",
    "cta": "Check availability & book",
    "cta2": "See prices",
    "pick": "Check availability & book",
    "facts": ["Fixed price upfront", "Meet and greet in KRK arrivals", "Cashless payment, VAT invoice"],
    "fleet_h": "Fleet",
    "fleet_sub": "Our six cars, each for a different job.",
    "car_notes": {
        "jcw": ["Midnight Black", "1–2 passengers · cabin bags or 1 medium suitcase", "Transfers, Zakopane, city & events"],
        "m4":  ["San Marino Blue", "1–2 passengers with luggage · AWD (all-season Zakopane ready)", "Transfers, Zakopane, weddings"],
        "m3":  ["Toronto Red", "Up to 3 passengers with full luggage · 4-door sedan, M Performance Carbon", "Transfers, Zakopane, weddings"],
        "fl5": ["Championship White", "Up to 3 passengers with full luggage (4 doors, large boot)", "Transfers, Zakopane, weddings"],
        "s2k": ["Black", "1 passenger · naturally aspirated, 9,000 rpm", "JDM Icon Pickup, JDM Experience, weddings"],
        "fd":  ["Yellow", "1 passenger · JDM icon", "JDM Icon Pickup, JDM Experience, weddings"],
    },
    "services_h": "Services and prices",
    "services_sub": "Gross prices, VAT included. Fixed fare, no meter.",
    "from": "from", "currency": "PLN",
    "services": {
        "airport": ["KRK airport transfer", "Kraków Balice airport to Kraków, or Kraków to the airport. Meet and greet in arrivals."],
        "hero":    ["JDM Icon Airport Pickup", "You ride in the S2000 or RX-7. Your luggage travels in a dedicated support car."],
        "zakopane":["Kraków / KRK → Zakopane", "One way, door to door."],
        "hourly":  ["Driver on demand", "3 hours and up to 100 km, for meetings, dinner or the city."],
        "cruise":  ["Chauffeured JDM Experience · 2h", "2 hours and up to 60 km as a passenger in a Japanese icon."],
        "wedding": ["Weddings and events", "4 hours. MINI, Civic, M4 and M3 up to 80 km; S2000 and RX-7 up to 60 km."],
    },
    "how_h": "How it works",
    "how": [
        ["Select", "Pick your car, service and date. Fixed price upfront."],
        ["Confirm & Pay", "We confirm availability and send a cashless payment link (card, BLIK, transfer or VAT invoice)."],
        ["Pickup", "Your driver meets you at your address or inside the KRK arrivals hall."],
    ],
    "form_h": "Book your date",
    "form_sub": "Check availability and book your date. Fast confirmation with a cashless payment link.",
    "partner": "Hotels, concierges and event agencies: direct partner booking available.",
    "f_service": "Service", "f_car": "Car", "f_date": "Date", "f_time": "Time",
    "f_from": "From", "f_to": "To", "f_pax": "Passengers", "f_bags": "Luggage",
    "f_flight": "Flight number",
    "f_name": "Full name", "f_email": "Email", "f_phone": "Phone / WhatsApp", "f_notes": "Notes",
    "f_choose": "Choose",
    "f_from_ph": "e.g. KRK Balice airport", "f_to_ph": "e.g. hotel, Old Town", "f_flight_ph": "e.g. FR1234",
    "date_note": "Standard minimum 24h notice. For today, message us on {wa}.",
    "bags": ["No luggage", "Cabin bag only", "1 large suitcase", "2 large suitcases", "More"],
    "price_label": "Price", "price_note": "gross, VAT included",
    "hero_bag_note": "Your luggage travels in a dedicated support car.",
    "pax_notes": {
        "jcw": "1–2 passengers with cabin bags or 1 medium suitcase.",
        "m4": "1–2 passengers with luggage. 3 passengers without large suitcases.",
        "m3": "Up to 3 passengers with full luggage (4-door sedan).",
        "fl5": "Up to 3 passengers with full luggage.",
        "s2k": "This car takes 1 passenger.",
        "fd": "This car takes 1 passenger.",
    },
    "upsell": "Lots of luggage? Add a dedicated trailing luggage car",
    "zakopane_bags": "For heavy luggage to Zakopane, choose the BMW M3 or Civic Type R, or message us on WhatsApp for a support-car quote.",
    "zakopane_m3": "M3 RWD runs in dry conditions; for winter mountain weather we recommend the AWD M4 Competition xDrive.",
    "consent": "I agree to {company}, Kraków, processing my data to handle this booking. The data controller is {company}, contact: {email}.",
    "submit": "Book",
    "sending": "Sending...",
    "ok_h": "Thank you.",
    "ok_p": "Your booking request has been received. We will reply shortly with confirmation and payment details.",
    "err": "Sending failed. Please email {email} or message us on WhatsApp.",
    "preview": "(Preview: the form is not connected yet.)",
    "footer": "{company}, Kraków.",
    "switch": "PL", "switch_href": "../pl/",
},
}

for _l, _add in ADD.items():
    for _k, _v in _add.items():
        if isinstance(_v, dict) and isinstance(TEXT[_l].get(_k), dict):
            TEXT[_l][_k].update(_v)
        else:
            TEXT[_l][_k] = _v
TEXT.update(TEXT_INTL)
LANGS = ["en", "pl", "he", "ja", "zh"]

CSS = r"""
:root{--bg:#0e0e0e;--panel:#161616;--line:#2a2a2a;--fg:#f2efe8;--mute:#a19d94;--red:#c8102e;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 var(--sans);-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header{position:sticky;top:0;z-index:5;background:rgba(14,14,14,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;height:60px}
.mark{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:600;letter-spacing:.18em;font-size:15px}
.hb{display:inline-flex;align-items:center}.hb img{display:block;width:26px;height:26px}.hb .seal{display:none}
.seal{display:inline-grid;place-items:center;width:26px;height:26px;background:var(--red);color:#fff;font-style:normal;font-weight:600;font-size:15px;border-radius:3px;letter-spacing:0}
nav{display:flex;gap:22px;align-items:center;font-size:14px}
nav a{text-decoration:none;color:var(--mute)}nav a:hover{color:var(--fg)}
nav .lang{border:1px solid var(--line);padding:4px 9px;border-radius:3px;color:var(--fg)}
@media(max-width:720px){nav a.hide-sm{display:none}}
.hero{padding:88px 0 72px;border-bottom:1px solid var(--line)}
.badge{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--mute);letter-spacing:.04em}
.badge:before{content:"";width:7px;height:7px;border-radius:50%;background:var(--red)}
h1,h2,h3{font-family:var(--serif);font-weight:400;letter-spacing:-.01em;margin:0}
h1{font-size:clamp(40px,7vw,78px);line-height:1.02;margin:18px 0 20px;max-width:12ch}
.lead{font-size:clamp(17px,2vw,20px);color:var(--mute);max-width:60ch;margin:0 0 32px}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;padding:14px 22px;border-radius:3px;text-decoration:none;font-weight:600;font-size:15px;border:1px solid var(--fg);cursor:pointer;font-family:var(--sans)}
.btn.primary{background:var(--fg);color:var(--bg)}.btn.primary:hover{background:#fff}
.btn.ghost{background:transparent;color:var(--fg)}.btn.ghost:hover{border-color:var(--mute)}
.facts{display:flex;flex-wrap:wrap;gap:10px 28px;margin:40px 0 0;padding:0;list-style:none;font-size:14px;color:var(--mute)}
.facts li:before{content:"";display:inline-block;width:14px;height:1px;background:var(--red);vertical-align:middle;margin-inline-end:10px}
section{padding:76px 0;border-bottom:1px solid var(--line)}
.sh{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap;margin-bottom:34px}
h2{font-size:clamp(30px,4vw,44px)}
.sub{color:var(--mute);margin:0;font-size:15px}
.fleet{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
@media(max-width:960px){.fleet{grid-template-columns:repeat(2,1fr)}}
@media(max-width:520px){.fleet{grid-template-columns:1fr}}
.car{background:var(--panel);border:1px solid var(--line);border-radius:4px;overflow:hidden}
.ph{position:relative;aspect-ratio:4/3;background:linear-gradient(160deg,#1d1d1d,#111);display:grid;place-items:center;overflow:hidden}
.ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ph .code{font-family:var(--serif);font-size:54px;color:#3a3936;letter-spacing:.02em}
.ph .hb{position:absolute;inset-inline-end:12px;top:12px;z-index:1}.ph .hb img{position:static;width:26px;height:26px;object-fit:contain}
.car .body{padding:16px 18px 20px}
.car h3{font-size:22px;margin-bottom:8px}
.car p{margin:0;font-size:14px;color:var(--mute)}.car p+p{margin-top:4px}
.svc{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
@media(max-width:620px){.svc{grid-template-columns:1fr}}
.s{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:22px 22px 18px;display:flex;flex-direction:column}
.s h3{font-size:23px;margin-bottom:8px}
.s .d{color:var(--mute);font-size:14px;margin:0 0 16px;flex:1}
.s .from{font-size:13px;color:var(--mute);margin-bottom:10px}
.s .from b{font-family:var(--serif);font-weight:400;font-size:28px;color:var(--fg);margin-inline-start:4px}
.s table{width:100%;border-collapse:collapse;font-size:14px}
.s td{padding:8px 0;border-top:1px solid var(--line)}.s td:last-child{text-align:end;white-space:nowrap}
.s .pick{margin-top:14px;font-size:14px;color:var(--fg);text-decoration:none;border-bottom:1px solid var(--red);align-self:flex-start;padding-bottom:2px;background:none;border-top:0;border-left:0;border-right:0;cursor:pointer;font-family:var(--sans)}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;counter-reset:n}
@media(max-width:720px){.how{grid-template-columns:1fr}}
.how div{border-top:1px solid var(--fg);padding-top:18px;counter-increment:n}
.how h3{font-size:22px;margin-bottom:6px}.how h3:before{content:"0" counter(n) "  ";color:var(--red);font-family:var(--sans);font-size:13px;vertical-align:middle;margin-inline-end:8px}
.how p{margin:0;color:var(--mute);font-size:15px}
.formgrid{display:grid;grid-template-columns:1fr 1.4fr;gap:48px}
@media(max-width:860px){.formgrid{grid-template-columns:1fr}}
form{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}
.full{grid-column:1/-1}
label{display:block;font-size:13px;color:var(--mute);margin-bottom:6px}
input,select,textarea{width:100%;background:var(--panel);border:1px solid var(--line);color:var(--fg);border-radius:3px;padding:12px;font:15px var(--sans)}
input:focus,select:focus,textarea:focus{outline:none;border-color:var(--fg)}
select{appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--mute) 50%),linear-gradient(135deg,var(--mute) 50%,transparent 50%);background-position:calc(100% - 18px) 52%,calc(100% - 13px) 52%;background-size:5px 5px;background-repeat:no-repeat;padding-inline-end:34px}
[dir=rtl] select{background-position:13px 52%,18px 52%}
input[type=date],input[type=time]{color-scheme:dark}
textarea{min-height:90px;resize:vertical}
.price{grid-column:1/-1;display:flex;justify-content:space-between;align-items:baseline;border:1px solid var(--line);border-inline-start:3px solid var(--red);padding:14px 16px;border-radius:3px;background:var(--panel)}
.price b{font-family:var(--serif);font-weight:400;font-size:30px}
.price span{font-size:13px;color:var(--mute)}
.note{grid-column:1/-1;font-size:13px;color:var(--mute);margin:-4px 0 0;min-height:1em}
.consent{grid-column:1/-1;display:flex;gap:10px;align-items:flex-start;font-size:13px;color:var(--mute)}
.consent input{width:18px;height:18px;margin-top:2px;flex:none;accent-color:var(--red)}
.done{display:none;border:1px solid var(--line);border-inline-start:3px solid var(--red);padding:26px;border-radius:3px;background:var(--panel)}
.done h3{font-size:28px;margin-bottom:6px}.done p{margin:0;color:var(--mute)}
.err{grid-column:1/-1;color:#ff8b8b;font-size:14px;display:none}
.pln{font-size:.78em;color:#75726b;font-family:var(--sans);font-weight:400;margin-inline-start:6px}
.from .pln,.price .pln{font-size:.55em}
.price{flex-wrap:wrap;gap:4px 12px}
.s td:last-child{padding-inline-start:12px}
.col{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--fg);margin:0 0 8px}
.dot{width:11px;height:11px;border-radius:50%;border:1px solid #4a4a4a;flex:none}
.datenote{grid-column:1/-1;font-size:13px;color:var(--mute);margin:-4px 0 0}
.upsell{grid-column:1/-1;display:none;gap:10px;align-items:center;font-size:14px;border:1px dashed var(--line);padding:12px 14px;border-radius:3px;margin:0}
.upsell input{width:18px;height:18px;flex:none;accent-color:var(--red)}
.contact{display:flex;gap:18px;flex-wrap:wrap;margin-top:14px;font-size:15px}
.partner{margin-top:26px;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--mute)}
.langs{display:flex;border:1px solid var(--line);border-radius:3px;padding:2px;gap:2px}
.langs a{padding:3px 6px;font-size:12px;letter-spacing:.04em;color:var(--mute);border-radius:2px}
.langs a.on{color:var(--fg);background:#232323}
@media(max-width:720px){nav{gap:12px}.mark{font-size:13px;letter-spacing:.14em}}
.s .cars{font-size:14px;color:var(--fg);margin:0;padding-top:10px;border-top:1px solid var(--line)}
.s .x{font-size:13px;color:var(--mute);margin:-6px 0 16px}
.side{list-style:none;padding:0;margin:20px 0 0;font-size:14px}
.side li{padding:6px 0;border-top:1px solid var(--line)}.side li:before{content:"";display:inline-block;width:14px;height:1px;background:var(--red);vertical-align:middle;margin-inline-end:10px}
.wbtn{background:none;border:0;padding:0;color:inherit;font:inherit;text-decoration:underline;cursor:pointer}
.wbox{display:none;margin-top:14px;border:1px solid var(--line);border-inline-start:3px solid var(--red);background:var(--panel);padding:14px 16px;border-radius:3px;font-size:15px}
.wbox.open{display:block}.wbox img{display:block;width:160px;height:160px;margin-top:12px;background:#fff;border-radius:3px}
.wbox .close{float:inline-end;background:none;border:0;color:var(--mute);cursor:pointer;font-size:18px;line-height:1}
footer{padding:34px 0 50px;color:var(--mute);font-size:13px}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
@font-face{font-family:'Poppins';font-style:normal;font-weight:300;font-display:swap;src:url(../fonts/poppins-latin-300-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Poppins';font-style:normal;font-weight:300;font-display:swap;src:url(../fonts/poppins-latin-ext-300-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Poppins';font-style:normal;font-weight:400;font-display:swap;src:url(../fonts/poppins-latin-400-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Poppins';font-style:normal;font-weight:400;font-display:swap;src:url(../fonts/poppins-latin-ext-400-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Poppins';font-style:normal;font-weight:500;font-display:swap;src:url(../fonts/poppins-latin-500-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Poppins';font-style:normal;font-weight:500;font-display:swap;src:url(../fonts/poppins-latin-ext-500-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
/* ---- HOIDA theme (from hoida.eu: #121212 / #FEF0E5, Poppins Light, champagne-gold monogram) ---- */
:root{--bg:#121212;--panel:#181716;--line:#2c2a27;--fg:#FEF0E5;--mute:#a79f96;--red:#C9B8A3;
--gold:linear-gradient(180deg,#F0E9DB 0%,#BBAA97 100%);
--serif:"Poppins",-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans Hebrew","Hiragino Sans","PingFang SC","Microsoft YaHei",sans-serif;
--sans:var(--serif)}
body{font-weight:300;letter-spacing:.02em;line-height:1.6}
header{background:rgba(18,18,18,.92)}
h1,h2,h3{font-weight:300;letter-spacing:.01em}
h1{font-size:clamp(38px,6.4vw,72px);line-height:1.08;max-width:14ch}
h2{font-size:clamp(28px,3.6vw,40px)}
.mark{font-weight:400;letter-spacing:.28em;font-size:14px;color:#E9DFCE}
.mark .bn{background:var(--gold);-webkit-background-clip:text;background-clip:text;color:transparent}
.hb img{width:30px;height:30px}
.seal{background:none;border:1px solid #C9B8A3;color:#E9DFCE;border-radius:2px;font-weight:400}
nav a{text-transform:uppercase;letter-spacing:.12em;font-size:12.5px}
.langs a{letter-spacing:.08em}.langs a.on{background:#26231f;color:#F0E9DB}
.badge{letter-spacing:.12em;text-transform:uppercase;font-size:12px}
.btn{border-radius:24px;font-weight:400;letter-spacing:.06em;padding:14px 28px}
.btn.primary{background:var(--fg);color:#121212;border-color:var(--fg)}.btn.primary:hover{background:#fff7ef}
.btn.ghost{border-color:rgba(254,240,229,.45)}.btn.ghost:hover{border-color:var(--fg)}
.car,.s{border-radius:6px}
.ph{background:linear-gradient(160deg,#1c1a18,#121212)}
.ph .code{color:#2f2b27;font-weight:300}
.ph .hb img{width:28px;height:28px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.5))}
.car h3,.s h3{font-weight:400}
.s .from b,.price b{font-weight:300}
.s .pick{letter-spacing:.06em}
.how div{border-top-color:#C9B8A3}
input,select,textarea{border-radius:4px;font-weight:300}
.price,.done,.wbox{border-radius:6px}
.pln{color:#7f7870;font-weight:300}
.dot{border-color:#4a4744}
.upsell{border-radius:6px}
.tagline{margin:-4px 0 22px;font-size:clamp(15px,1.6vw,18px);letter-spacing:.14em;background:var(--gold);-webkit-background-clip:text;background-clip:text;color:transparent;display:inline-block}
"""

JS = r"""
(function(){
var D=window.__DATA__,T=D.t,f=document.getElementById('q'),
 sv=f.service,car=f.car,pax=f.passengers,bags=f.luggage,addon=f.luggage_car,
 priceBox=document.getElementById('price'),priceVal=document.getElementById('priceVal'),
 note=document.getElementById('note'),up=document.getElementById('upsell'),fl=document.getElementById('flightWrap');
function pln(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ')+' '+T.currency}
function eur(n){return '€'+n}
function iso(x){return '\u2066'+x+'\u2069'}
function svc(){return D.services.filter(function(s){return s.id===sv.value})[0]}
function fillCars(keep){
  var s=svc();car.innerHTML='<option value="">'+T.f_choose+'</option>';
  fl.style.display=s&&(s.id==='airport'||s.id==='hero')?'block':'none';
  if(!s){car.disabled=true;update();return}
  car.disabled=false;
  var keys=s.custom||Object.keys(s.prices);
  keys.forEach(function(k){
    var p=s.prices[k],o=document.createElement('option');o.value=k;
    o.textContent=D.cars[k].name+(p?' · '+iso(eur(p[0])+' ('+pln(p[1])+')'):'');car.appendChild(o)});
  if(keep&&keys.indexOf(keep)>-1)car.value=keep;
  else if(keys.length===1)car.value=keys[0];
  update(true);
}
function update(rebuildPax){
  var s=svc(),c=car.value,p=s&&c?s.prices[c]:null;
  var max=c?D.cars[c].max_pax:3,cur=+pax.value||1;
  if(rebuildPax!==false){pax.innerHTML='';for(var i=1;i<=max;i++){var o=document.createElement('option');o.value=i;o.textContent=i;pax.appendChild(o)}
    pax.value=Math.min(cur,max);}
  var heavy=(c==='m4'&&(bags.selectedIndex>=3||(+pax.value===3&&bags.selectedIndex>=2)))||(c==='jcw'&&bags.selectedIndex>=3);
  var custom=!!(s&&s.custom);
  var showUp=!!(s&&s.id==='airport'&&heavy);
  up.style.display=showUp?'flex':'none';if(!showUp)addon.checked=false;
  var e=p?p[0]+(addon.checked?D.addon[0]:0):0,z=p?p[1]+(addon.checked?D.addon[1]:0):0;
  if(p){priceBox.style.display='flex';priceVal.innerHTML='<span dir="ltr">'+eur(e)+'<span class="pln">'+pln(z)+'</span>'+'</span>'}
  else priceBox.style.display='none';
  f.price_eur.value=e||'';f.price_pln.value=z||'';
  f.service_label.value=s?T.services[s.id][0]:'';
  f.car_label.value=c?D.cars[c].name:'';
  var msg=[];
  if(c)msg.push(T.pax_notes[c]);
  if(s&&s.id==='hero')msg.push(T.hero_bag_note);
  if(s&&s.id==='zakopane'&&heavy)msg.push(T.zakopane_bags);
  if(s&&s.id==='zakopane'&&c==='m3')msg.push(T.zakopane_m3);
  if(s&&s.id==='auschwitz'&&heavy)msg.push(T.route_bags);
  if(custom&&c)msg.push(T.custom_note);
  if(s&&T.svc_extra[s.id])msg.push(T.svc_extra[s.id]);
  note.textContent=msg.join(' ');
}
sv.addEventListener('change',function(){fillCars(car.value)});
car.addEventListener('change',function(){update(true)});
pax.addEventListener('change',function(){update(false)});
bags.addEventListener('change',function(){update(false)});
addon.addEventListener('change',function(){update(false)});
document.querySelectorAll('[data-pick]').forEach(function(b){b.addEventListener('click',function(){
  sv.value=b.getAttribute('data-pick');fillCars(car.value);
  document.getElementById('quote').scrollIntoView({behavior:'smooth'});
})});
// attribution for the 4-week test
var u=new URLSearchParams(location.search);
['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid'].forEach(function(k){if(u.get(k))f[k].value=u.get(k)});
f.referrer.value=document.referrer||'';
var d=new Date();d.setDate(d.getDate()+1);f.date.min=d.toISOString().slice(0,10);
f.addEventListener('submit',function(ev){
  ev.preventDefault();var btn=f.querySelector('button[type=submit]'),err=document.getElementById('err');
  err.style.display='none';btn.disabled=true;btn.textContent=T.sending;
  function ok(preview){f.style.display='none';var dn=document.getElementById('done');dn.style.display='block';
    if(preview)dn.querySelector('p').textContent+=' '+T.preview;
    if(window.gtag)gtag('event','generate_lead',{value:+f.price_eur.value||0,currency:'EUR'});}
  if(D.endpoint.indexOf('YOUR_FORM_ID')>-1){setTimeout(function(){ok(true)},400);return}
  fetch(D.endpoint,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}})
   .then(function(r){if(r.ok)ok(false);else throw 0})
   .catch(function(){err.style.display='block';btn.disabled=false;btn.textContent=T.submit});
});
document.querySelectorAll('[data-wechat]').forEach(function(b){b.addEventListener('click',function(){
  var w=document.getElementById('wechat');if(!w)return;w.classList.toggle('open');
  if(w.classList.contains('open'))w.scrollIntoView({behavior:'smooth',block:'center'});
})});
fillCars();
})();
"""

def e(s): return html.escape(str(s), quote=True)

def fmt_price(n, lang):
    return f"{n:,}".replace(",", " ")

def money(pair, t):
    eur, pln = pair
    return f'<span dir="ltr">€{eur}<span class="pln">{fmt_price(pln, None)} {t["currency"]}</span></span>'

MONO = ('<span class="hb"><img src="../img/h-monogram.png" alt="HOIDA.GT" '
        'onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'inline-grid\'">'
        '<span class="seal">H</span></span>')

def build(lang):
    t = TEXT[lang]
    c = CONFIG
    # \u2068/\u2069 isolate the company name and email so punctuation stays put in Hebrew
    sub = lambda s: s.format(company="\u2068" + c["company"] + "\u2069", email="\u2068" + c["email"] + "\u2069")
    langs_html = "".join(
        f'<a href="../{l}/" hreflang="{l}" lang="{l}"{" class=on aria-current=page" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{c["domain"]}/{l}/">' for l in LANGS)
    wa = f'<a href="{c["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>'
    contacts = [f'<a href="mailto:{c["email"]}">{c["email"]}</a>', wa]
    if lang == "ja":
        contacts.append(f'<a href="{c["line"]}" target="_blank" rel="noopener">LINE</a>')
    if lang == "zh":
        contacts.append(f'<button type="button" class="wbtn" data-wechat>{e(t["wechat_btn"])}</button>')
    contacts_html = "".join(contacts)
    wechat_box = ""
    if lang == "zh":
        wechat_box = f'''<div class="wbox" id="wechat" role="dialog" aria-label="WeChat"><button type="button" class="close" data-wechat aria-label="×">×</button>
      {e(t["wechat_label"])}：<b dir="ltr">{e(c["wechat_id"])}</b><img src="../img/wechat-qr.png" alt="WeChat QR" onerror="this.remove()"></div>'''
    side_html = "".join(f"<li>{e(x)}</li>" for x in t.get("sidebar", []))
    side_html = f'<ul class="side">{side_html}</ul>' if side_html else ""
    extra = t.get("svc_extra", {})

    cars_html = ""
    for k, car in CARS.items():
        col, n1, n2 = t["car_notes"][k]
        cars_html += f"""
      <article class="car">
        <div class="ph"><span class="code">{e(car['code'])}</span>{MONO}
          <img src="../img/{e(car['img'])}" alt="{e(car['name'])}" loading="lazy" onerror="this.remove()"></div>
        <div class="body"><h3>{e(car['name'])}</h3><p class="col"><span class="dot" style="background:{car['swatch']}"></span>{e(col)}</p><p>{e(n1)}</p><p>{e(n2)}</p></div>
      </article>"""

    svc_html = ""
    for s in SERVICES:
        name, desc = t["services"][s["id"]]
        x = f'<p class="x">{e(extra[s["id"]])}</p>' if s["id"] in extra else ""
        if s.get("custom"):
            head = f'<div class="from"><b>{e(t["custom_quote"])}</b></div>'
            body = f'<p class="cars">{e(t["custom_cars"])} ' + ", ".join(e(CARS[k]["name"]) for k in s["custom"]) + "</p>"
        else:
            lo = min(s["prices"].values(), key=lambda p: p[0])
            head = f'<div class="from">{t["from"]}<b>{money(lo, t)}</b>{t.get("from_post", "")}</div>'
            body = "<table>" + "".join(
                f"<tr><td>{e(CARS[k]['name'])}</td><td>{money(p, t)}</td></tr>"
                for k, p in s["prices"].items()) + "</table>"
        svc_html += f"""
      <div class="s">
        <h3>{e(name)}</h3><p class="d">{e(desc)}</p>{x}
        {head}
        {body}
        <button type="button" class="pick" data-pick="{s['id']}">{e(t['pick'])}</button>
      </div>"""

    how_html = "".join(f"<div><h3>{e(h)}</h3><p>{e(p)}</p></div>" for h, p in t["how"])
    facts = "".join(f"<li>{e(x)}</li>" for x in t["facts"])
    svc_opts = "".join(f'<option value="{s["id"]}">{e(t["services"][s["id"]][0])}</option>' for s in SERVICES)
    bag_opts = "".join(f'<option>{e(b)}</option>' for b in t["bags"])
    hidden = "".join(f'<input type="hidden" name="{n}">' for n in
        ["price_eur","price_pln","service_label","car_label","utm_source","utm_medium","utm_campaign","utm_term","utm_content","gclid","referrer"])

    data = {
        "lang": lang, "endpoint": c["form_endpoint"],
        "cars": {k: {"name": v["name"], "max_pax": v["max_pax"]} for k, v in CARS.items()},
        "services": SERVICES, "addon": c["luggage_car"],
        "t": {k: t[k] for k in ["f_choose","currency","pax_notes","hero_bag_note","zakopane_bags","zakopane_m3","route_bags","custom_note","svc_extra","sending","submit","preview","services"]},
    }

    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}" dir="{t.get('dir', 'ltr')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])} | {e(c['brand'])}</title>
<meta name="description" content="{e(c['brand'])}: {e(t['description'])}">
<link rel="canonical" href="{c['domain']}/{lang}/">
{hreflang}
<link rel="alternate" hreflang="x-default" href="{c['domain']}/en/">
<meta property="og:title" content="{e(c['brand'])} · {e(t['h1'])}">
<meta property="og:site_name" content="{e(c['brand'])}">
<meta property="og:description" content="{e(t['description'])}">
<meta name="theme-color" content="#121212">
<!-- Google Ads tag goes here once the account exists; the form fires a generate_lead event on success. -->
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap bar">
  <a class="mark" href="./" aria-label="{e(c['brand'])}">{MONO}<span class="bn">{e(c['wordmark'])}</span></a>
  <nav><a class="hide-sm" href="#fleet">{e(t['nav_fleet'])}</a><a class="hide-sm" href="#services">{e(t['nav_services'])}</a>
  <a href="#quote">{e(t['nav_quote'])}</a><span class="langs">{langs_html}</span></nav>
</div></header>

<div class="hero"><div class="wrap">
  <span class="badge">{e(t['badge'])}</span>
  <h1>{e(t['h1'])}</h1>
  <p class="tagline">{e(t['tagline'])}</p>
  <p class="lead">{e(t['lead'])}</p>
  <div class="btns"><a class="btn primary" href="#quote">{e(t['cta'])}</a><a class="btn ghost" href="#services">{e(t['cta2'])}</a></div>
  <ul class="facts">{facts}</ul>
</div></div>

<section id="fleet"><div class="wrap">
  <div class="sh"><h2>{e(t['fleet_h'])}</h2><p class="sub">{e(t['fleet_sub'])}</p></div>
  <div class="fleet">{cars_html}
  </div>
</div></section>

<section id="services"><div class="wrap">
  <div class="sh"><h2>{e(t['services_h'])}</h2><p class="sub">{e(t['services_sub'])}</p></div>
  <div class="svc">{svc_html}
  </div>
</div></section>

<section><div class="wrap">
  <div class="sh"><h2>{e(t['how_h'])}</h2></div>
  <div class="how">{how_html}</div>
</div></section>

<section id="quote"><div class="wrap formgrid">
  <div><h2>{e(t['form_h'])}</h2><p class="sub" style="margin-top:14px">{e(t['form_sub'])}</p>
    <div class="contact">{contacts_html}</div>{wechat_box}{side_html}
    <p class="partner">{e(t['partner'])}</p></div>
  <div>
  <form id="q">
    <input type="hidden" name="lang" value="{lang}">{hidden}
    <input type="hidden" name="_subject" value="HOIDA.GT: new booking request ({lang.upper()})">
    <div class="full"><label for="service">{e(t['f_service'])}</label>
      <select id="service" name="service" required><option value="">{e(t['f_choose'])}</option>{svc_opts}</select></div>
    <div class="full"><label for="car">{e(t['f_car'])}</label><select id="car" name="car" required disabled></select></div>
    <div class="price" id="price" style="display:none"><span>{e(t['price_label'])}, {e(t['price_note'])}</span><b id="priceVal"></b></div>
    <p class="note" id="note"></p>
    <div><label for="date">{e(t['f_date'])}</label><input id="date" name="date" type="date" required></div>
    <div><label for="time">{e(t['f_time'])}</label><input id="time" name="time" type="time" required></div>
    <p class="datenote">{t['date_note'].format(wa=wa)}</p>
    <div class="full" id="flightWrap" style="display:none"><label for="flight">{e(t['f_flight'])}</label><input id="flight" name="flight" placeholder="{e(t['f_flight_ph'])}" autocomplete="off"></div>
    <div><label for="from">{e(t['f_from'])}</label><input id="from" name="from" placeholder="{e(t['f_from_ph'])}" required></div>
    <div><label for="to">{e(t['f_to'])}</label><input id="to" name="to" placeholder="{e(t['f_to_ph'])}"></div>
    <div><label for="passengers">{e(t['f_pax'])}</label><select id="passengers" name="passengers"></select></div>
    <div><label for="luggage">{e(t['f_bags'])}</label><select id="luggage" name="luggage">{bag_opts}</select></div>
    <label class="upsell" id="upsell"><input type="checkbox" name="luggage_car" value="yes"><span>{e(t['upsell'])}: <span dir="ltr"><b>+€{c['luggage_car'][0]}</b><span class="pln">{fmt_price(c['luggage_car'][1], None)} {t['currency']}</span></span></span></label>
    <div class="full"><label for="name">{e(t['f_name'])}</label><input id="name" name="name" autocomplete="name" required></div>
    <div><label for="email">{e(t['f_email'])}</label><input id="email" name="email" type="email" autocomplete="email" required></div>
    <div><label for="phone">{e(t['f_phone'])}</label><input id="phone" name="phone" type="tel" autocomplete="tel" required></div>
    <div class="full"><label for="notes">{e(t['f_notes'])}</label><textarea id="notes" name="notes"></textarea></div>
    <label class="consent"><input type="checkbox" name="consent" value="yes" required><span>{e(sub(t['consent']))}</span></label>
    <p class="err" id="err">{e(sub(t['err']))}</p>
    <div class="full"><button class="btn primary" type="submit">{e(t['submit'])}</button></div>
  </form>
  <div class="done" id="done"><h3>{e(t['ok_h'])}</h3><p>{e(t['ok_p'])}</p></div>
  </div>
</div></section>

<footer><div class="wrap"><span>{e(sub(t['footer']))}</span><span class="contact" style="margin:0">{contacts_html}</span></div></footer>
<script>window.__DATA__={json.dumps(data, ensure_ascii=False)};</script>
<script>{JS}</script>
</body>
</html>
"""

ROOT = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>HOIDA.GT</title>
<meta name="robots" content="noindex">
<script>var l=(navigator.language||'').toLowerCase().slice(0,2);if(l==='iw')l='he';location.replace((['pl','he','ja','zh'].indexOf(l)>-1?l:'en')+'/'+location.search);</script>
<noscript><meta http-equiv="refresh" content="0;url=en/"></noscript>
</head><body style="background:#121212"></body></html>
"""

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
    for lang in LANGS:
        os.makedirs(os.path.join(out, lang), exist_ok=True)
        with open(os.path.join(out, lang, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(build(lang))
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(ROOT)
    with open(os.path.join(out, "img", "README.txt"), "w", encoding="utf-8") as fh:
        fh.write("H monogram: h-monogram.png (taken from the hoida.eu logo; replace with an SVG if you have one and update MONO in build.py). WeChat QR for /zh/: wechat-qr.png.\nCar photos: " + ", ".join(v["img"] for v in CARS.values()) + "\nLandscape, about 1600x1200. Missing photos fall back to the chassis-code tile.\n")
    print("built", out)
