import streamlit as st
import json
import os
from pathlib import Path

st.set_page_config(
    page_title="PharmTrack — Pharmacist Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DATA_DIR  = Path(__file__).parent.parent / "data"
DATA_FILE = DATA_DIR / "pharmdata.json"
AUTH_FILE = DATA_DIR / "pharma_auth.json"

DATA_DIR.mkdir(exist_ok=True)

# ── Helpers ──
def load_data():
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"pharmacies": [], "medicines": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def load_auth():
    if AUTH_FILE.exists():
        with open(AUTH_FILE) as f:
            return json.load(f)
    return {}

def save_auth(auth):
    with open(AUTH_FILE, "w") as f:
        json.dump(auth, f, indent=2)

def get_status(qty):
    if qty == 0: return "Out of stock", "🔴"
    if qty < 15: return "Low stock",    "🟡"
    return            "In stock",     "🟢"

# ── Session state ──
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "pharm_name" not in st.session_state:
    st.session_state.pharm_name = ""
if "pharm_id" not in st.session_state:
    st.session_state.pharm_id = None

# ── CSS ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.main .block-container { padding-top: 1rem; max-width: 860px; }
.login-box {
    max-width: 400px; margin: 60px auto; background: white;
    padding: 40px 36px; border-radius: 20px;
    border: 1px solid #e0e0d8; box-shadow: 0 4px 24px rgba(0,0,0,.07);
}
.dash-header {
    background: linear-gradient(135deg, #085041, #0F6E56);
    color: white; padding: 20px 24px; border-radius: 16px;
    margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center;
}
.med-row { background: white; border-radius: 10px; padding: 12px 14px; border: 1px solid #eee; margin-bottom: 6px; }
.stat-box { background: white; border-radius: 10px; padding: 12px; text-align: center; border: 1px solid #eee; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════
# LOGIN SCREEN
# ══════════════════════════════════════
if not st.session_state.logged_in:
    st.markdown('<div style="text-align:center;margin-top:40px">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center;margin-bottom:24px">
            <div style="width:60px;height:60px;background:#0F6E56;border-radius:16px;display:inline-flex;align-items:center;justify-content:center;color:white;font-size:30px;font-weight:700;margin-bottom:12px">+</div>
            <h2 style="margin:0">Pharmacist Login</h2>
            <p style="color:#888;font-size:14px;margin-top:4px">Manage your pharmacy stock and location</p>
        </div>
        """, unsafe_allow_html=True)

        pharm_name = st.text_input("Pharmacy name", placeholder="e.g. MedPlus Pharmacy")
        pin        = st.text_input("PIN (4 digits)", type="password", max_chars=4, placeholder="••••")

        if st.button("Login / Register", type="primary", use_container_width=True):
            if not pharm_name.strip():
                st.error("Enter your pharmacy name")
            elif len(pin) != 4 or not pin.isdigit():
                st.error("PIN must be exactly 4 digits")
            else:
                auth = load_auth()
                key  = pharm_name.strip().lower()
                if key in auth:
                    if auth[key]["pin"] != pin:
                        st.error("Wrong PIN. Try again.")
                    else:
                        st.session_state.logged_in  = True
                        st.session_state.pharm_name = auth[key]["name"]
                        st.session_state.pharm_id   = auth[key]["id"]
                        st.rerun()
                else:
                    import time
                    new_id = int(time.time())
                    auth[key] = {"name": pharm_name.strip(), "pin": pin, "id": new_id}
                    save_auth(auth)
                    # Add pharmacy to global data
                    data = load_data()
                    data["pharmacies"].append({
                        "id": new_id, "name": pharm_name.strip(),
                        "addr": "", "phone": "", "open": "9am – 9pm",
                        "lat": 26.3469, "lng": 92.6847
                    })
                    save_data(data)
                    st.session_state.logged_in  = True
                    st.session_state.pharm_name = pharm_name.strip()
                    st.session_state.pharm_id   = new_id
                    st.success("Registered! Welcome to PharmTrack.")
                    st.rerun()

        st.caption("First time? Enter your pharmacy name and choose a 4-digit PIN to register.")
        st.markdown("<br>", unsafe_allow_html=True)
        st.page_link("app.py", label="← Back to user app", icon="💊")

    st.stop()

# ══════════════════════════════════════
# DASHBOARD (logged in)
# ══════════════════════════════════════
data = load_data()
pharm_id   = st.session_state.pharm_id
pharm_name = st.session_state.pharm_name
my_meds    = [m for m in data["medicines"] if m.get("pharm") == pharm_name]
my_pharma  = next((p for p in data["pharmacies"] if p["id"] == pharm_id), {})

# Header
hc1, hc2 = st.columns([6, 1])
with hc1:
    st.markdown(f"""
    <div class="dash-header">
        <div>
            <div style="font-size:18px;font-weight:600">🏥 {pharm_name}</div>
            <div style="font-size:12px;opacity:.7;margin-top:2px">{my_pharma.get('addr','Set your address in Profile tab')} · {my_pharma.get('open','')}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with hc2:
    if st.button("Logout", use_container_width=True):
        st.session_state.logged_in  = False
        st.session_state.pharm_name = ""
        st.session_state.pharm_id   = None
        st.rerun()

# Dashboard tabs
tab_stock, tab_alerts, tab_profile, tab_guide = st.tabs(["📦 My Stock", "🔔 Alerts", "📍 My Location", "📖 Guide"])

# ══════════════════════════════════════
# MY STOCK TAB
# ══════════════════════════════════════
with tab_stock:
    ok  = sum(1 for m in my_meds if m["qty"] >= 15)
    low = sum(1 for m in my_meds if 0 < m["qty"] < 15)
    out = sum(1 for m in my_meds if m["qty"] == 0)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🟢 In stock",    ok)
    c2.metric("🟡 Low stock",   low)
    c3.metric("🔴 Out of stock", out)
    c4.metric("📦 Total items", len(my_meds))

    st.markdown("---")

    # ── Add medicine form ──
    with st.expander("➕ Add new medicine", expanded=(len(my_meds) == 0)):
        with st.form("add_med_form", clear_on_submit=True):
            fc1, fc2 = st.columns(2)
            with fc1:
                new_name = st.text_input("Medicine name *", placeholder="e.g. Paracetamol 500mg")
                new_cat  = st.selectbox("Category", ["Antibiotic","Painkiller","Antacid","Vitamin","Antidiabetic","Antihypertensive","Other"])
                new_qty  = st.number_input("Quantity *", min_value=0, value=0, step=1)
            with fc2:
                new_unit   = st.selectbox("Unit", ["tablets","capsules","strips","bottles","vials","sachets"])
                new_price  = st.number_input("Price per unit (₹)", min_value=0.0, value=0.0, step=0.5)
                new_expiry = st.text_input("Expiry (YYYY-MM)", placeholder="e.g. 2026-12")

            if st.form_submit_button("Add medicine", type="primary", use_container_width=True):
                if not new_name.strip():
                    st.error("Medicine name is required")
                else:
                    import time
                    new_med = {
                        "id": int(time.time()), "name": new_name.strip(),
                        "cat": new_cat, "qty": int(new_qty), "unit": new_unit,
                        "pharm": pharm_name, "expiry": new_expiry, "price": new_price
                    }
                    data["medicines"].append(new_med)
                    save_data(data)
                    st.success(f"✅ {new_name} added!")
                    st.rerun()

    st.markdown("### My medicines")

    if not my_meds:
        st.info("No medicines yet. Use the form above to add your first medicine.")
    else:
        # Search within my stock
        search_q = st.text_input("", placeholder="🔍 Filter my medicines…", label_visibility="collapsed")
        display_meds = my_meds
        if search_q:
            q = search_q.lower()
            display_meds = [m for m in my_meds if q in m["name"].lower() or q in m["cat"].lower()]

        for med in display_meds:
            status, dot = get_status(med["qty"])
            with st.container():
                col_info, col_qty, col_btns = st.columns([4, 2, 3])

                with col_info:
                    st.markdown(f"{dot} **{med['name']}**")
                    st.caption(f"{med['cat']} · ₹{med.get('price','—')} · exp {med.get('expiry','—')}")

                with col_qty:
                    st.markdown(f"**{med['qty']}** {med['unit']}")
                    st.caption(status)

                with col_btns:
                    b1, b2, b3 = st.columns(3)
                    with b1:
                        if st.button("−", key=f"dec_{med['id']}", help="Decrease by 1"):
                            for m in data["medicines"]:
                                if m["id"] == med["id"]:
                                    m["qty"] = max(0, m["qty"] - 1)
                            save_data(data)
                            st.rerun()
                    with b2:
                        if st.button("+", key=f"inc_{med['id']}", help="Increase by 1"):
                            for m in data["medicines"]:
                                if m["id"] == med["id"]:
                                    m["qty"] = m["qty"] + 1
                            save_data(data)
                            st.rerun()
                    with b3:
                        if st.button("🗑", key=f"del_{med['id']}", help="Remove"):
                            data["medicines"] = [m for m in data["medicines"] if m["id"] != med["id"]]
                            save_data(data)
                            st.rerun()

                # Inline qty editor
                with st.expander(f"Set exact quantity for {med['name']}", expanded=False):
                    new_qty_val = st.number_input("Exact quantity", min_value=0, value=med["qty"], key=f"exact_{med['id']}", step=1)
                    if st.button("Update quantity", key=f"upd_{med['id']}"):
                        for m in data["medicines"]:
                            if m["id"] == med["id"]:
                                m["qty"] = int(new_qty_val)
                        save_data(data)
                        st.success("Updated!")
                        st.rerun()

                st.divider()

# ══════════════════════════════════════
# ALERTS TAB
# ══════════════════════════════════════
with tab_alerts:
    alerts = [m for m in my_meds if m["qty"] < 15]
    if not alerts:
        st.success("✅ All your medicines are well stocked!")
    else:
        st.warning(f"⚠️ {len(alerts)} medicines need restocking")
        for med in alerts:
            status, dot = get_status(med["qty"])
            c1, c2, c3 = st.columns([4, 2, 2])
            with c1:
                st.markdown(f"{dot} **{med['name']}**")
                st.caption(med["cat"])
            with c2:
                st.markdown(f"**{med['qty']}** {med['unit']} left")
            with c3:
                st.markdown(f"_{status}_")
            st.divider()

# ══════════════════════════════════════
# PROFILE / LOCATION TAB
# ══════════════════════════════════════
with tab_profile:
    st.markdown("### Pharmacy profile")
    st.caption("This information appears on the user-facing map")

    with st.form("profile_form"):
        p_name  = st.text_input("Pharmacy name",   value=my_pharma.get("name",""))
        p_addr  = st.text_area("Address",           value=my_pharma.get("addr",""),   placeholder="Street, area, city")
        p_phone = st.text_input("Phone number",     value=my_pharma.get("phone",""),  placeholder="+91 XXXXX XXXXX")
        p_open  = st.text_input("Opening hours",    value=my_pharma.get("open","9am – 9pm"), placeholder="e.g. 8am – 10pm")

        st.markdown("#### 📍 GPS Coordinates")
        st.caption("Right-click on Google Maps → 'What's here?' → copy the numbers shown")
        lc1, lc2 = st.columns(2)
        with lc1:
            p_lat = st.number_input("Latitude",  value=float(my_pharma.get("lat", 26.3469)), format="%.5f", step=0.0001)
        with lc2:
            p_lng = st.number_input("Longitude", value=float(my_pharma.get("lng", 92.6847)), format="%.5f", step=0.0001)

        if st.form_submit_button("💾 Save profile — users will see this on the map", type="primary", use_container_width=True):
            for p in data["pharmacies"]:
                if p["id"] == pharm_id:
                    p["name"]  = p_name
                    p["addr"]  = p_addr
                    p["phone"] = p_phone
                    p["open"]  = p_open
                    p["lat"]   = p_lat
                    p["lng"]   = p_lng
            # Also update medicines with new name if changed
            if p_name != pharm_name:
                for m in data["medicines"]:
                    if m["pharm"] == pharm_name:
                        m["pharm"] = p_name
                st.session_state.pharm_name = p_name
            save_data(data)
            st.success("✅ Profile saved! Your pin is now visible on the user map.")
            st.rerun()

    # Map preview
    st.markdown("#### Map preview")
    st.caption("This is how your pin looks on the user map")
    try:
        import folium
        from streamlit_folium import st_folium
        preview_map = folium.Map(location=[my_pharma.get("lat",26.3469), my_pharma.get("lng",92.6847)], zoom_start=15)
        folium.Marker(
            location=[my_pharma.get("lat",26.3469), my_pharma.get("lng",92.6847)],
            popup=my_pharma.get("name","Your pharmacy"),
            tooltip=f"📍 {my_pharma.get('name','Your pharmacy')}",
            icon=folium.DivIcon(
                html='<div style="width:34px;height:34px;background:#085041;border-radius:50%;border:3px solid white;display:flex;align-items:center;justify-content:center;color:white;font-size:18px;font-weight:700;box-shadow:0 2px 10px rgba(0,0,0,.3)">+</div>',
                icon_size=(34,34), icon_anchor=(17,17)
            )
        ).add_to(preview_map)
        st_folium(preview_map, width="100%", height=220, returned_objects=[])
    except ImportError:
        st.info("Map preview requires: `pip install folium streamlit-folium`")

# ══════════════════════════════════════
# GUIDE TAB
# ══════════════════════════════════════
with tab_guide:
    st.markdown("### How to use PharmTrack as a pharmacist")
    st.markdown("""
**Step 1 — Set your location**
Go to the "My Location" tab. Enter your pharmacy address and GPS coordinates.
To get coordinates: open Google Maps, right-click your pharmacy location → click the numbers at the top of the popup to copy. Paste latitude and longitude here. Tap Save.

**Step 2 — Add your medicines**
Go to "My Stock" → click "Add new medicine". Fill in the name, category, quantity and price. Repeat for all medicines you stock.

**Step 3 — Update stock daily**
Use the **+** and **−** buttons next to each medicine after every sale or restock.
For bulk updates, click the medicine to open the "Set exact quantity" panel.

**Step 4 — Watch the Alerts tab**
Any medicine below 15 units appears here automatically. Check it each morning to know what to reorder.

---
**What customers see:**
- Your pharmacy pin on the map
- All your medicines with current stock levels
- A "Get directions" button that opens Google Maps navigation to your door

---
**How to share the app:**
Deploy on Streamlit Cloud (free):
1. Push this folder to GitHub
2. Go to share.streamlit.io
3. Connect your repo → Deploy
4. Share the public URL with customers
    """)
