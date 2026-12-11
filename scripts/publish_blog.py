"""
publish_blog.py
================
Chhindwara Home Services 2027 — Index/Homepage Blog Generator
My City Service

Usage:
    export DEEPSEEK_API_KEY="sk-..."
    export WP_URL="https://www.mycityservice.in"
    export WP_USERNAME="your_wp_username"
    export WP_APP_PASSWORD="xxxx xxxx xxxx xxxx"
    python scripts/publish_blog.py
"""

import os
import re
import json
import requests
import datetime

# =========================================================
# ===== API & CONFIG ======================================
# =========================================================
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
WP_URL = os.getenv("WP_URL")
WP_USERNAME = os.getenv("WP_USERNAME")
WP_APP_PASSWORD = os.getenv("WP_APP_PASSWORD")

# =========================================================
# ===== COMPANY CONSTANTS =================================
# =========================================================
COMPANY_NAME = "My City Service"
COMPANY_WEBSITE = "https://www.mycityservice.in"
COMPANY_PHONE = "+919584670816"
COMPANY_PHONE_DISPLAY = "+91 95846 70816"
COMPANY_WHATSAPP = "https://wa.me/919584670816"
COMPANY_YOUTUBE = "https://youtube.com/@MyCityService"
COMPANY_INSTAGRAM = "https://instagram.com/mycityservice.in"
COMPANY_FACEBOOK = "https://facebook.com/MyCityService"
COMPANY_LINKEDIN = "https://linkedin.com/in/my-city-service"
COMPANY_X = "https://x.com/mycityservice9"
COMPANY_PINTEREST = "https://pin.it/6WQE1XxYG"
COMPANY_REDDIT = "https://www.reddit.com/u/MyCityService/s/RHB7Srwvja"
COMPANY_PUBLIC = "https://public.app/deeplink/user/IKg7OAdA1xbz3j3HpyGRaeKjy673"
COMPANY_WA_CHANNEL = "https://whatsapp.com/channel/0029VbAbZ4M5K3zTCiDwsS2e"
PLAYSTORE = "https://play.google.com/store/apps/details?id=com.myapp.sservices&pcampaignid=web_share"
APPSTORE = "https://apps.apple.com/in/app/my-city-service/id6761624595"

# =========================================================
# ===== CITY DATA (Chhindwara) ============================
# =========================================================
CITY = {
    "key": "chhindwara",
    "name": "Chhindwara",
    "pin": "480001",
    "localities": [
        "Parasia Road", "Nagpur Road", "Gulabra", "Civil Lines",
        "Budhwari Bazar", "Saraswati Nagar", "Khajri Road",
        "Chandangaon", "Railway Colony", "Narsinghpur Road"
    ],
    "rates": [
        ("Electrician & Plumber", "Tap fixing, fan/switch repair, minor fault checkup", "~₹149 se shuru"),
        ("AC Servicing & Repair", "Foam-jet AC service, cooling inspection & repair", "~₹399 se shuru"),
        ("Surface & Deep Cleaning", "Machine floor scrubbing, bathroom/sofa/tank cleaning", "~₹5/sq.ft. ya ~₹499 se shuru"),
        ("Women Salon at Home", "Waxing, cleanup, facial, pedicure & hair spa", "~₹199 se shuru"),
    ],
    "internal_links": [
        ("Surface Cleaning in Chhindwara", "https://cityservice.app/surface-cleaning-in-chhindwara/"),
        ("AC Repair in Chhindwara", "https://seoniservice.in/ac-repair-in-chhindwara/"),
        ("Plumber in Chhindwara", "https://cityservice.app/plumber-in-chhindwara/"),
        ("Home Services in Jabalpur 2027", "https://cityservice.app/home-services-in-jabalpur-2027/"),
    ],
}

# =========================================================
# ===== CSS BLOCK =========================================
# =========================================================
CSS_BLOCK = """<style>
  :root{--navy:#071936;--navy-mid:#0D2B5C;--cyan:#0EA5E9;--cyan-bright:#38BDF8;--green:#16A34A;--green-hover:#15803D;--bg-sky:#E0F4FC;--bg-light:#F8FAFC;--text-dark:#1E293B;--text-muted:#475569;--white:#FFFFFF;}
  .mcs-cwa-wrap{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--text-dark);line-height:1.68;max-width:920px;margin:0 auto;padding:12px;}
  .mcs-cwa-hero{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-mid) 100%);color:var(--white);padding:38px 28px;border-radius:16px;margin-bottom:24px;border-bottom:5px solid var(--cyan);box-shadow:0 10px 25px rgba(7,25,54,.16);}
  .mcs-pill{display:inline-block;background:var(--cyan);color:#04132B;font-weight:800;font-size:12.5px;letter-spacing:.5px;text-transform:uppercase;padding:6px 15px;border-radius:50px;margin-bottom:16px;}
  .mcs-cwa-hero h2{color:var(--white)!important;font-size:clamp(23px,3.8vw,31px);font-weight:800;line-height:1.26;margin:0 0 14px 0;}
  .mcs-cwa-hero h2 span{color:var(--cyan-bright);}
  .mcs-cwa-hero p{color:#CBD5E1;font-size:15.5px;margin:0 0 22px 0;max-width:740px;}
  .mcs-btn-row{display:flex;flex-wrap:wrap;gap:12px;}
  .mcs-btn-green{display:inline-block;background:var(--green);color:var(--white)!important;font-weight:700;padding:12px 22px;border-radius:8px;text-decoration:none!important;font-size:14.5px;border:1.5px solid #4ADE80;transition:.2s ease;}
  .mcs-btn-green:hover{background:var(--green-hover);}
  .mcs-btn-cyan{display:inline-block;background:var(--cyan);color:#04132B!important;font-weight:800;padding:12px 22px;border-radius:8px;text-decoration:none!important;font-size:14.5px;transition:.2s ease;}
  .mcs-btn-cyan:hover{background:var(--cyan-bright);}
  .mcs-aeo-box{background:var(--bg-sky);border-left:5px solid #0284C7;border-radius:12px;padding:20px 24px;margin-bottom:24px;}
  .mcs-aeo-box strong.aeo-head{color:var(--navy);font-size:16.5px;display:block;margin-bottom:8px;}
  .mcs-aeo-box p{margin:0;font-size:15px;color:var(--text-dark);}
  .mcs-h2{color:var(--navy)!important;font-size:21px;font-weight:800;border-left:5px solid var(--cyan);padding-left:12px;margin:32px 0 16px 0;line-height:1.3;}
  .mcs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:20px 0;}
  .mcs-card{background:var(--white);border:1px solid #CBD5E1;border-top:4px solid #0284C7;border-radius:12px;padding:18px;box-shadow:0 4px 12px rgba(7,25,54,.04);}
  .mcs-card h3{color:var(--navy)!important;font-size:17px;font-weight:800;margin:0 0 8px 0;}
  .mcs-card p{font-size:14.5px;color:var(--text-muted);margin:0;}
  .mcs-table-wrap{overflow-x:auto;border-radius:12px;border:1px solid #CBD5E1;margin:16px 0 8px 0;}
  .mcs-table{width:100%;border-collapse:collapse;text-align:left;font-size:14.5px;background:var(--white);}
  .mcs-table th{background:var(--navy);color:var(--white);padding:13px 16px;font-weight:700;}
  .mcs-table td{padding:12px 16px;border-bottom:1px solid #E2E8F0;}
  .mcs-table tr:nth-child(even) td{background:#F0F9FF;}
  .mcs-geo-box{background:#F0F9FF;border:1px solid #BAE6FD;border-radius:12px;padding:22px;margin:28px 0;}
  .mcs-tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}
  .mcs-tag{background:var(--navy);color:var(--cyan-bright);font-size:13.5px;font-weight:600;padding:6px 14px;border-radius:50px;}
  .mcs-faq{border:1px solid #CBD5E1;border-radius:10px;margin-bottom:12px;background:var(--white);}
  .mcs-faq summary{padding:16px 18px;font-weight:700;color:var(--navy);cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;}
  .mcs-faq summary::-webkit-details-marker{display:none;}
  .mcs-faq summary::after{content:"+";color:#0284C7;font-size:22px;font-weight:800;}
  .mcs-faq[open] summary::after{content:"−";}
  .mcs-faq-body{padding:12px 18px 16px;border-top:1px solid #E2E8F0;color:#334155;font-size:14.5px;}
  .mcs-internal{background:var(--bg-light);border:1px dashed #94A3B8;border-radius:10px;padding:15px 18px;margin:24px 0;font-size:14px;}
  .mcs-internal a{color:var(--navy);font-weight:700;text-decoration:underline;}
  .mcs-cta-box{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-mid) 100%);color:var(--white);padding:32px 24px;border-radius:16px;text-align:center;margin-top:32px;}
  .mcs-cta-box h3{color:var(--cyan-bright)!important;font-size:23px;font-weight:800;margin:0 0 10px 0;}
  .mcs-cta-box p{color:#CBD5E1;margin:0 auto 20px;max-width:640px;font-size:15px;}
  .mcs-social-hub{background:var(--bg-light);border:1px solid #CBD5E1;border-radius:14px;padding:22px;margin-top:22px;}
  .mcs-social-hub h4{color:var(--navy)!important;font-size:16.5px;font-weight:800;margin:0 0 14px 0;text-align:center;}
  .mcs-social-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;}
  .mcs-social-pill{display:inline-block;background:var(--white);color:var(--navy)!important;border:1.5px solid #0284C7;padding:7px 14px;border-radius:8px;font-size:13.5px;font-weight:700;text-decoration:none!important;transition:.2s ease;}
  .mcs-social-pill:hover{background:var(--navy);color:var(--cyan-bright)!important;}
</style>"""

# =========================================================
# ===== DEEPSEEK API ======================================
# =========================================================
def call_deepseek(prompt):
    if not DEEPSEEK_API_KEY:
        raise ValueError("DEEPSEEK_API_KEY not set")
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {DEEPSEEK_API_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "Return ONLY valid JSON. No markdown fences. Follow instructions exactly."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 3500,
    }
    r = requests.post(url, headers=headers, json=data, timeout=120)
    r.raise_for_status()
    content = r.json()["choices"][0]["message"]["content"].strip()
    content = re.sub(r"^```(?:json)?\s*", "", content)
    content = re.sub(r"\s*```$", "", content)
    return json.loads(content, strict=False)

# =========================================================
# ===== CONTENT GENERATION ================================
# =========================================================
def generate_city_content():
    c = CITY
    prompt = f"""You are an SEO/AEO/GEO content writer for My City Service (home services platform in Madhya Pradesh, India).

Write in Hinglish (Hindi-English mix, Roman script) for city: {c['name']} (PIN {c['pin']}).

Return ONLY valid JSON in this exact structure:
{{
  "hero_title": "Main H2 heading for hero (<=100 chars, must contain '{c['name']}' and '2027' and 'Home Services')",
  "hero_paragraph": "1-2 sentence hero paragraph in Hinglish (mention doorstep repairs & care)",
  "intro_paragraph": "2-3 sentence intro paragraph in Hinglish (mention common problems: bijli fault, tap leak, AC issue, cleaning, parlour)",
  "service_cards": [
    {{"emoji":"⚡","title":"Electrician & Wiring Solutions","desc":"short 1-line Hinglish description"}},
    {{"emoji":"🚰","title":"Plumber & Water Fittings","desc":"short 1-line Hinglish description"}},
    {{"emoji":"❄️","title":"AC Repair & Foam-Jet Service","desc":"short 1-line Hinglish description"}},
    {{"emoji":"🧹","title":"Surface & Full Home Deep Cleaning","desc":"short 1-line Hinglish description"}},
    {{"emoji":"💄","title":"Women Salon & Mehndi at Home","desc":"short 1-line Hinglish description"}},
    {{"emoji":"🛡️","title":"Pest Control & Carpenter","desc":"short 1-line Hinglish description"}}
  ],
  "faqs": [
    {{"question":"Chhindwara mein 2027 mein best home service kaise chunein?","answer":"2-3 sentence Hinglish answer, mention {c['name']} and PIN {c['pin']}"}},
    {{"question":"My City Service {c['name']} mein kaun-kaun si services deta hai?","answer":"2-3 sentence Hinglish answer"}},
    {{"question":"{c['name']} ke kin-kin areas mein doorstep service uplabdh hai?","answer":"2-3 sentence Hinglish answer listing some localities"}},
    {{"question":"{c['name']} mein home service charges 2027 mein kya rahenge?","answer":"2-3 sentence Hinglish answer (mention ₹149, ₹199, ₹399, ₹499)"}},
    {{"question":"{c['name']} mein ghar baithe service kaise book karein?","answer":"2-3 sentence Hinglish answer (mention app + WhatsApp {COMPANY_PHONE_DISPLAY})"}}
  ]
}}

Rules:
- Do NOT invent prices. Only mention ₹149, ₹199, ₹399, ₹499 (already known starting rates).
- Do NOT mention insurance, bima, free, job guarantee.
- Mention "My City Service" brand naturally.
- FAQs must be conversational questions locals ask.
- All text must be in Hinglish (Roman script), not pure Hindi or pure English.
"""
    return call_deepseek(prompt)

# =========================================================
# ===== SCHEMA BUILDERS ===================================
# =========================================================
def build_business_schema():
    c = CITY
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "HomeAndConstructionBusiness",
                "@id": f"{COMPANY_WEBSITE}/#{c['key']}-hub",
                "name": f"My City Service – {c['name']}",
                "url": COMPANY_WEBSITE,
                "telephone": COMPANY_PHONE,
                "priceRange": "₹₹",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": c["name"],
                    "addressRegion": "Madhya Pradesh",
                    "postalCode": c["pin"],
                    "addressCountry": "IN",
                },
                "areaServed": [{"@type": "City", "name": c["name"], "postalCode": c["pin"],
                                "containedInPlace": {"@type": "State", "name": "Madhya Pradesh"}}]
                              + [{"@type": "Place", "name": f"{loc}, {c['name']}"} for loc in c["localities"]],
                "sameAs": [COMPANY_WEBSITE, COMPANY_INSTAGRAM, COMPANY_FACEBOOK, COMPANY_YOUTUBE,
                           COMPANY_X, COMPANY_LINKEDIN, COMPANY_PINTEREST, COMPANY_REDDIT,
                           COMPANY_PUBLIC, COMPANY_WA_CHANNEL],
            }
        ],
    }
    return json.dumps(schema, ensure_ascii=False)

def build_faq_schema(faqs):
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["question"],
             "acceptedAnswer": {"@type": "Answer", "text": f["answer"]}}
            for f in faqs
        ],
    }, ensure_ascii=False)

# =========================================================
# ===== HTML BUILDER ======================================
# =========================================================
def build_html(data):
    c = CITY
    name, pin = c["name"], c["pin"]

    cards_html = ""
    for card in data["service_cards"]:
        cards_html += f"""
        <div class="mcs-card">
          <h3>{card['emoji']} {card['title']}</h3>
          <p>{card['desc']}</p>
        </div>"""

    rates_html = ""
    for cat, work, price in c["rates"]:
        rates_html += f"""
        <tr>
          <td><strong>{cat}</strong></td>
          <td>{work}</td>
          <td>{price}</td>
        </tr>"""

    tags_html = "".join(f'<span class="mcs-tag">{loc}</span>' for loc in c["localities"])

    faq_html = ""
    for i, f in enumerate(data["faqs"]):
        open_attr = " open" if i == 0 else ""
        faq_html += f"""
        <details class="mcs-faq"{open_attr}>
          <summary>{f['question']}</summary>
          <div class="mcs-faq-body">{f['answer']}</div>
        </details>"""

    links_html = " &bull; ".join(
        f'<a href="{url}">{text}</a>' for text, url in c["internal_links"]
    )

    wa_link = f"{COMPANY_WHATSAPP}?text=Namaste%20My%20City%20Service%2C%20mujhe%20{name}%20mein%20service%20book%20karni%20hai."

    return f"""{CSS_BLOCK}
<article class="mcs-cwa-wrap">

  <div class="mcs-cwa-hero">
    <span class="mcs-pill">KYC-Verified Local Partners &bull; {name} ({pin}) – 2027</span>
    <h2>{data['hero_title']}</h2>
    <p>{data['hero_paragraph']}</p>
    <div class="mcs-btn-row">
      <a href="{wa_link}" target="_blank" rel="noopener" class="mcs-btn-green">💬 Book on WhatsApp</a>
      <a href="#cwa-rates" class="mcs-btn-green">Check 2027 Rate Overview</a>
      <a href="{PLAYSTORE}" target="_blank" rel="noopener" class="mcs-btn-cyan">📲 Download Android App</a>
    </div>
  </div>

  <div class="mcs-aeo-box">
    <strong class="aeo-head">✨ Quick Answer: {name} Mein 2027 Mein Best Home Service Kaise Book Karein?</strong>
    <p>
      <strong>My City Service</strong> (<a href="{COMPANY_WEBSITE}" target="_blank" rel="noopener" style="color:#0284C7;font-weight:700;">www.mycityservice.in</a>)
      {name} ({pin}) mein KYC-verified technicians ke saath doorstep Electrician, Plumber, AC Repair,
      Surface &amp; Full Home Deep Cleaning, Women Salon at Home, Mehndi aur Pest Control services pradan karta hai.
      Basic service visits lagbhag <strong>₹149 se shuru</strong> hoti hain—slot book karne ke liye My City Service App download karein
      ya WhatsApp (<a href="{COMPANY_WHATSAPP}" target="_blank" rel="noopener" style="color:#0284C7;font-weight:700;">{COMPANY_PHONE_DISPLAY}</a>) par message karein.
    </p>
  </div>

  <p>{data['intro_paragraph']}</p>

  <h2 class="mcs-h2">My City Service {name} Mein Kaun-Kaun Si Services Deta Hai?</h2>
  <div class="mcs-grid">{cards_html}
  </div>

  <h2 id="cwa-rates" class="mcs-h2">{name} Mein Service Charges 2027 Mein Kya Rahenge? (Rate Overview)</h2>
  <p style="font-size:14.5px;color:var(--text-muted);margin-bottom:10px;">
    Neeche diye gaye rates approximate starting estimates hain; exact rate card aap booking se pehle My City Service App par dekh sakte hain:
  </p>
  <div class="mcs-table-wrap">
    <table class="mcs-table">
      <thead>
        <tr><th>Service Category</th><th>Popular Work in {name}</th><th>Starting Price (Approx.)</th></tr>
      </thead>
      <tbody>{rates_html}
      </tbody>
    </table>
  </div>

  <div class="mcs-geo-box">
    <h3 style="color:var(--navy);margin:0 0 8px 0;font-size:19px;font-weight:800;">📍 {name} ({pin}) Mein Hamari Doorstep Coverage</h3>
    <p style="margin:0;font-size:14.5px;color:#334155;">
      Hamari local partner team poore {name} shahar aur sabhi mukhya colonies mein uniform aur proper tools ke saath service deti hai:
    </p>
    <div class="mcs-tags">{tags_html}</div>
  </div>

  <h2 class="mcs-h2">{name} Home Services 2027 – Aksar Puche Jane Wale Sawal (FAQs)</h2>
  {faq_html}

  <div class="mcs-internal">
    <strong>🔗 {name} Dedicated Service Pages &amp; Other Cities:</strong>
    {links_html}
  </div>

  <section class="mcs-cta-box">
    <h3>{name} Mein Ghar Baithe Bharosemand Service Book Karein</h3>
    <p>Electrician, Plumber, AC Repair, Cleaning, Salon aur Carpenter ab ek hi app mein. My City Service App download karein ya seedhe WhatsApp par apna slot book karein!</p>
    <div class="mcs-btn-row" style="justify-content:center;">
      <a href="{PLAYSTORE}" target="_blank" rel="noopener" class="mcs-btn-cyan">📲 Android (Google Play)</a>
      <a href="{APPSTORE}" target="_blank" rel="noopener" class="mcs-btn-cyan">🍎 iPhone (App Store)</a>
      <a href="{wa_link}" target="_blank" rel="noopener" class="mcs-btn-green">💬 WhatsApp Booking</a>
    </div>
  </section>

  <div class="mcs-social-hub">
    <h4>🌐 My City Service – Official Website &amp; Social Profiles</h4>
    <div class="mcs-social-grid">
      <a href="{COMPANY_WEBSITE}" target="_blank" rel="noopener" class="mcs-social-pill">🌐 Official Website</a>
      <a href="{COMPANY_WA_CHANNEL}" target="_blank" rel="noopener" class="mcs-social-pill">📢 WhatsApp Channel</a>
      <a href="{COMPANY_INSTAGRAM}" target="_blank" rel="noopener" class="mcs-social-pill">📸 Instagram</a>
      <a href="{COMPANY_FACEBOOK}" target="_blank" rel="noopener" class="mcs-social-pill">📘 Facebook</a>
      <a href="{COMPANY_YOUTUBE}" target="_blank" rel="noopener" class="mcs-social-pill">▶️ YouTube</a>
      <a href="{COMPANY_X}" target="_blank" rel="noopener" class="mcs-social-pill">✖️ X (Twitter)</a>
      <a href="{COMPANY_LINKEDIN}" target="_blank" rel="noopener" class="mcs-social-pill">💼 LinkedIn</a>
      <a href="{COMPANY_PINTEREST}" target="_blank" rel="noopener" class="mcs-social-pill">📌 Pinterest</a>
      <a href="{COMPANY_REDDIT}" target="_blank" rel="noopener" class="mcs-social-pill">🤖 Reddit</a>
      <a href="{COMPANY_PUBLIC}" target="_blank" rel="noopener" class="mcs-social-pill">📰 Public App</a>
    </div>
    <p style="text-align:center;font-size:13px;color:var(--text-muted);margin:12px 0 0 0;">
      WhatsApp Business: <strong>{COMPANY_PHONE_DISPLAY}</strong>
    </p>
  </div>

</article>

<script type="application/ld+json">{build_business_schema()}</script>
<script type="application/ld+json">{build_faq_schema(data['faqs'])}</script>
"""

# =========================================================
# ===== WORDPRESS PUBLISH =================================
# =========================================================
def publish_page(data, html):
    """Creates/updates a WordPress PAGE (so it can be set as homepage)."""
    if not (WP_URL and WP_USERNAME and WP_APP_PASSWORD):
        raise ValueError("WordPress credentials not set")

    c = CITY
    title = f"Top Home Services in {c['name']} in 2027: Trusted Doorstep Repairs & Care – My City Service"
    slug = f"home-services-in-{c['key']}-2027"
    meta = (f"My City Service {c['name']} ({c['pin']}) mein KYC-verified Electrician, Plumber, AC Repair, "
            f"Cleaning, Salon & Pest Control doorstep services deta hai. Basic visit ~₹149 se shuru. "
            f"Call {COMPANY_PHONE_DISPLAY}.")[:160]

    endpoint = f"{WP_URL.rstrip('/')}/wp-json/wp/v2/pages"

    # Check if page already exists (by slug)
    existing = requests.get(endpoint, params={"slug": slug}, auth=(WP_USERNAME, WP_APP_PASSWORD))
    if existing.status_code == 200 and existing.json():
        page_id = existing.json()[0]["id"]
        print(f"♻️  Existing page found (ID {page_id}) — updating...")
        r = requests.post(f"{endpoint}/{page_id}", auth=(WP_USERNAME, WP_APP_PASSWORD),
                          json={
                              "title": title,
                              "content": html,
                              "status": "publish",
                              "meta": {
                                  "_yoast_wpseo_metadesc": meta,
                                  "_yoast_wpseo_title": title,
                                  "_yoast_wpseo_focuskw": f"home services in {c['name']} 2027",
                              },
                          }, timeout=60)
    else:
        print(f"🆕 Creating new page...")
        r = requests.post(endpoint, auth=(WP_USERNAME, WP_APP_PASSWORD),
                          json={
                              "title": title,
                              "content": html,
                              "status": "publish",
                              "slug": slug,
                              "meta": {
                                  "_yoast_wpseo_metadesc": meta,
                                  "_yoast_wpseo_title": title,
                                  "_yoast_wpseo_focuskw": f"home services in {c['name']} 2027",
                              },
                          }, timeout=60)

    if r.status_code in (200, 201):
        result = r.json()
        print(f"✅ Published Page: {title}")
        print(f"   URL: {result.get('link')}")
        print(f"   Page ID: {result.get('id')}")
        print(f"\n➡️  NEXT STEP: WordPress Admin → Settings → Reading → Homepage = 'Top Home Services in {c['name']}...'")
        return result
    print(f"❌ WordPress Error {r.status_code}: {r.text[:400]}")
    return None

# =========================================================
# ===== MAIN ==============================================
# =========================================================
def main():
    print(f"🌆 Building {CITY['name']} Home Services 2027 index page...")
    data = generate_city_content()
    if not data:
        print("❌ DeepSeek returned no data")
        return
    print(f"✅ Content generated ({len(data.get('faqs', []))} FAQs, {len(data.get('service_cards', []))} service cards)")
    html = build_html(data)
    print(f"✅ HTML built ({len(html)} chars)")
    publish_page(data, html)

if __name__ == "__main__":
    main()
