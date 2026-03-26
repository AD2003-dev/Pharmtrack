import streamlit as st
import json
import os
from pathlib import Path

st.set_page_config(
    page_title="PharmTrack — Find Medicines",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Set background image (relative path from app.py or absolute URL)
# Set background image (relative path from app.py or absolute URL)
def set_background_image(image_path: str):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url('image_path = "{image_path}"');
            background-size: cover;
            background-repeat: no-repeat;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
# Example usage:
# 1. Put your file in the project folder, e.g. 'background.jpg' or 'assets/bg.jpg'
# 2. Call set_background_image('background.jpg') or set_background_image('assets/bg.jpg')
set_background_image('background.jpg')

# ── Shared data file ──
DATA_FILE = Path(__file__).parent / "data" / "pharmdata.json"

def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"pharmacies": default_pharmacies(), "medicines": default_medicines()}

def default_pharmacies():
    return [
        {"id": 1, "name": "MedPlus Pharmacy",    "addr": "Nehru Park Rd, Nagaon", "phone": "+91 98765 43210", "open": "8am – 10pm", "lat": 26.3501, "lng": 92.6870},
        {"id": 2, "name": "Apollo Pharmacy",      "addr": "AT Road, Nagaon",       "phone": "+91 98765 11223", "open": "7am – 11pm", "lat": 26.3480, "lng": 92.6910},
        {"id": 3, "name": "Jan Aushadhi Kendra",  "addr": "Court Road, Nagaon",    "phone": "+91 99876 54321", "open": "9am – 8pm",  "lat": 26.3450, "lng": 92.6830},
    ]

def default_medicines():
    return [
        {"id":1,  "name":"Paracetamol 500mg",   "cat":"Painkiller",       "qty":240, "unit":"tablets",  "pharm":"MedPlus Pharmacy",   "expiry":"2026-12", "price":2.5},
        {"id":2,  "name":"Amoxicillin 250mg",    "cat":"Antibiotic",       "qty":8,   "unit":"strips",   "pharm":"Apollo Pharmacy",    "expiry":"2026-08", "price":45.0},
        {"id":3,  "name":"Omeprazole 20mg",       "cat":"Antacid",          "qty":0,   "unit":"capsules", "pharm":"Jan Aushadhi Kendra","expiry":"2026-10", "price":12.0},
        {"id":4,  "name":"Metformin 500mg",       "cat":"Antidiabetic",     "qty":180, "unit":"tablets",  "pharm":"MedPlus Pharmacy",   "expiry":"2027-03", "price":3.0},
        {"id":5,  "name":"Vitamin D3 60K",        "cat":"Vitamin",          "qty":14,  "unit":"capsules", "pharm":"Apollo Pharmacy",    "expiry":"2026-11", "price":18.0},
        {"id":6,  "name":"Atorvastatin 10mg",     "cat":"Antihypertensive", "qty":0,   "unit":"tablets",  "pharm":"Jan Aushadhi Kendra","expiry":"2026-07", "price":8.0},
        {"id":7,  "name":"Azithromycin 500mg",    "cat":"Antibiotic",       "qty":45,  "unit":"tablets",  "pharm":"MedPlus Pharmacy",   "expiry":"2026-09", "price":22.0},
        {"id":8,  "name":"Pantoprazole 40mg",     "cat":"Antacid",          "qty":6,   "unit":"strips",   "pharm":"Apollo Pharmacy",    "expiry":"2026-12", "price":15.0},
        {"id":9,  "name":"Cetirizine 10mg",       "cat":"Antibiotic",       "qty":120, "unit":"tablets",  "pharm":"MedPlus Pharmacy",   "expiry":"2027-01", "price":4.0},
        {"id":10, "name":"Calcium + D3",           "cat":"Vitamin",          "qty":9,   "unit":"sachets",  "pharm":"Jan Aushadhi Kendra","expiry":"2026-06", "price":10.0},
    ]

def get_status(qty):
    if qty == 0:   return "Out of stock", "🔴"
    if qty < 15:   return "Low stock",    "🟡"
    return              "In stock",     "🟢"

data = load_data()
medicines  = data["medicines"]
pharmacies = data["pharmacies"]

# ── CSS ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.main .block-container { padding-top: 1rem; padding-bottom: 2rem; max-width: 960px; }
.metric-card {
    background: white; border-radius: 12px; padding: 16px 12px;
    text-align: center; border: 1px solid #e8e8e4;
}
.metric-num { font-size: 28px; font-weight: 700; font-family: 'DM Mono', monospace; }
.metric-lbl { font-size: 12px; color: #888; margin-top: 2px; }
.med-card {
    background: cadetblue; border-radius: 12px; padding: 14px 16px;
    border: 1px solid #e8e8e4; margin-bottom: 8px;
    display: flex; align-items: center; gap: 12px;
}
.cat-chip {
    display: inline-block; font-size: 11px; font-weight: 600;
    padding: 3px 9px; border-radius: 20px; margin-right: 4px;
}
.pharm-header {
    background: linear-gradient (135deg, #0f6e56 , #085041);
    color: white; padding: 20px 24px; border-radius: 16px; margin-bottom: 20px;
}
div[data-testid="stHorizontalBlock"] > div { gap: 8px; }
</style>
""", unsafe_allow_html=True)

# ── Header ──
col_logo, col_title = st.columns([1, 8])
with col_logo:
    st.markdown('<div style="width:48px;height:48px;background:#0F6E56;border-radius:14px;display:flex;align-items:center;justify-content:center;color:white;font-size:26px;font-weight:700;margin-top:4px">+</div>', unsafe_allow_html=True)
with col_title:
    st.markdown("## PharmTrack")
    st.caption("Find medicines near you — Nagaon, Assam")

st.markdown("---")

# ── Tabs ──
tab_map, tab_stock, tab_search, tab_alerts = st.tabs(["🗺️ Find Pharmacy", "📦 Stock", "🔍 Search", "🔔 Alerts"])

# ═══════════════════════════════════════════
# TAB 1 — MAP
# ═══════════════════════════════════════════
with tab_map:
    try:
        import folium
        from streamlit_folium import st_folium

        m = folium.Map(location=[26.3469, 92.6847], zoom_start=14, tiles="OpenStreetMap")

        for p in pharmacies:
            meds_here = [med for med in medicines if med["pharm"] == p["name"]]
            med_rows = ""
            for med in meds_here:
                status, dot = get_status(med["qty"])
                color = "#0F6E56" if med["qty"] >= 15 else ("#BA7517" if med["qty"] > 0 else "#A32D2D")
                med_rows += f'<div style="display:flex;justify-content:space-between;padding:3px 0;border-bottom:1px solid #f0f0f0;font-size:12px"><span>{med["name"]}</span><span style="color:{color};font-weight:600">{med["qty"]} {med["unit"]}</span></div>'

            directions_url = f"https://www.google.com/maps/dir/?api=1&destination={p['lat']},{p['lng']}&travelmode=driving"
            popup_html = f"""
            <div style="font-family:'DM Sans',sans-serif;width:230px">
                <div style="background:#0F6E56;color:white;padding:10px 12px;border-radius:8px 8px 0 0;margin:-10px -10px 10px">
                    <b style="font-size:14px">{p['name']}</b><br>
                    <span style="font-size:11px;opacity:.8">{p['addr']} · {p['open']}</span>
                </div>
                <div style="padding:0 4px">
                    <b style="font-size:11px;color:#888;display:block;margin-bottom:4px">MEDICINES IN STOCK</b>
                    {med_rows if med_rows else '<div style="font-size:12px;color:#aaa">No medicines listed</div>'}
                    <a href="{directions_url}" target="_blank"
                       style="display:block;text-align:center;margin-top:10px;padding:8px;background:#0F6E56;color:white;border-radius:8px;font-size:12px;font-weight:600;text-decoration:none">
                       📍 Get Directions in Google Maps
                    </a>
                    <div style="font-size:11px;color:#888;text-align:center;margin-top:6px">{p['phone']}</div>
                </div>
            </div>
            """
            icon = folium.DivIcon(
                html=f'<div style="width:36px;height:36px;background:#0F6E56;border-radius:50%;border:3px solid white;display:flex;align-items:center;justify-content:center;color:white;font-size:20px;font-weight:700;box-shadow:0 3px 10px rgba(0,0,0,.3);cursor:pointer;line-height:30px;text-align:center">+</div>',
                icon_size=(36, 36), icon_anchor=(18, 18)
            )
            folium.Marker(
                location=[p["lat"], p["lng"]],
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"📍 {p['name']}",
                icon=icon
            ).add_to(m)

        st.info("💡 Tap any green marker to see medicines available and get directions", icon="ℹ️")
        st_folium(m, width="100%", height=450, returned_objects=[])

        st.markdown("### Pharmacies near you")
        for p in pharmacies:
            meds_here = [med for med in medicines if med["pharm"] == p["name"]]
            ok  = sum(1 for m2 in meds_here if m2["qty"] >= 15)
            low = sum(1 for m2 in meds_here if 0 < m2["qty"] < 15)
            out = sum(1 for m2 in meds_here if m2["qty"] == 0)
            with st.expander(f"📍 **{p['name']}** — {p['addr']}"):
                c1, c2, c3 = st.columns(3)
                c1.metric("In stock",    ok)
                c2.metric("Low stock",   low)
                c3.metric("Out of stock",out)
                st.caption(f"🕐 {p['open']}  |  📞 {p['phone']}")
                directions_url = f"https://www.google.com/maps/dir/?api=1&destination={p['lat']},{p['lng']}&travelmode=driving"
                st.link_button("📍 Get directions in Google Maps", directions_url)
                if meds_here:
                    for med in meds_here:
                        status, dot = get_status(med["qty"])
                        st.markdown(f"{dot} **{med['name']}** — {med['qty']} {med['unit']} · ₹{med.get('price','—')}")

    except ImportError:
        st.error("Install map packages: `pip install folium streamlit-folium`")
        st.code("pip install folium streamlit-folium", language="bash")

# ═══════════════════════════════════════════
# TAB 2 — STOCK
# ═══════════════════════════════════════════
with tab_stock:
    ok  = sum(1 for m in medicines if m["qty"] >= 15)
    low = sum(1 for m in medicines if 0 < m["qty"] < 15)
    out = sum(1 for m in medicines if m["qty"] == 0)

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(f'<div class="metric-card"><div class="metric-num" style="color:#0F6E56">{ok}</div><div class="metric-lbl">In stock</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="metric-card"><div class="metric-num" style="color:#BA7517">{low}</div><div class="metric-lbl">Low stock</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="metric-card"><div class="metric-num" style="color:#A32D2D">{out}</div><div class="metric-lbl">Out of stock</div></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="metric-card"><div class="metric-num" style="color:#185FA5">{len(medicines)}</div><div class="metric-lbl">Total items</div></div>', unsafe_allow_html=True)

    st.markdown("")
    filt = st.radio("Filter", ["All", "In stock", "Low stock", "Out of stock"], horizontal=True)

    filtered = medicines
    if filt == "In stock":    filtered = [m for m in medicines if m["qty"] >= 15]
    elif filt == "Low stock":  filtered = [m for m in medicines if 0 < m["qty"] < 15]
    elif filt == "Out of stock": filtered = [m for m in medicines if m["qty"] == 0]

    for med in filtered:
        status, dot = get_status(med["qty"])
        col_a, col_b = st.columns([5, 2])
        with col_a:
            st.markdown(f"{dot} **{med['name']}** · {med['cat']}")
            st.caption(f"{med['pharm']} · expires {med.get('expiry','—')}")
        with col_b:
            st.markdown(f"**{med['qty']}** {med['unit']}")
            st.caption(f"₹{med.get('price','—')} per unit")
        st.divider()

# ═══════════════════════════════════════════
# TAB 3 — SEARCH
# ═══════════════════════════════════════════
with tab_search:
    col_s, col_c = st.columns([3, 2])
    with col_s:
        query = st.text_input("", placeholder="🔍 Search medicines, categories, pharmacies…", label_visibility="collapsed")
    with col_c:
        cats = ["All"] + sorted(set(m["cat"] for m in medicines))
        cat_filter = st.selectbox("Category", cats, label_visibility="collapsed")

    results = medicines
    if query:
        q = query.lower()
        results = [m for m in results if q in m["name"].lower() or q in m["cat"].lower() or q in m["pharm"].lower()]
    if cat_filter != "All":
        results = [m for m in results if m["cat"] == cat_filter]

    if not query and cat_filter == "All":
        st.info("Type a medicine name, category, or pharmacy name to search")
    elif not results:
        st.warning(f"No medicines found for '{query}'")
    else:
        st.caption(f"{len(results)} result(s)")
        for med in results:
            status, dot = get_status(med["qty"])
            with st.container():
                c1, c2, c3 = st.columns([4, 2, 2])
                with c1:
                    st.markdown(f"{dot} **{med['name']}**")
                    st.caption(f"{med['cat']} · {med['pharm']}")
                with c2:
                    st.markdown(f"**{med['qty']}** {med['unit']}")
                with c3:
                    st.markdown(f"₹{med.get('price','—')}")
                st.divider()

# ═══════════════════════════════════════════
# TAB 4 — ALERTS
# ═══════════════════════════════════════════
with tab_alerts:
    alerts = [m for m in medicines if m["qty"] < 15]
    if not alerts:
        st.success("✅ All medicines are well stocked across all pharmacies!")
    else:
        st.warning(f"⚠️ {len(alerts)} medicines need attention")
        for med in alerts:
            status, dot = get_status(med["qty"])
            c1, c2, c3 = st.columns([4, 2, 2])
            with c1:
                st.markdown(f"{dot} **{med['name']}**")
                st.caption(med['pharm'])
            with c2:
                st.markdown(f"**{med['qty']}** {med['unit']} left")
            with c3:
                st.markdown(f"_{status}_")
            st.divider()
