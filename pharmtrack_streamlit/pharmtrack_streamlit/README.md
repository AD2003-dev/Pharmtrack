# PharmTrack — Streamlit App

A proper Streamlit pharmacy tracker with working maps (Folium + OpenStreetMap),
pharmacist login, stock management, and user-facing medicine finder.

---

## HOW TO RUN (5 minutes)

### Step 1 — Install Python packages
```bash
pip install -r requirements.txt
```

### Step 2 — Run the app
```bash
streamlit run app.py
```
Opens at: http://localhost:8501

---

## TWO PAGES (auto-appears in sidebar)

### app.py — User app (Find Medicines)
- Working Folium map with OpenStreetMap tiles (no API key needed)
- Tap pharmacy markers → see medicines in stock + Get Directions button
- Stock tab: browse all medicines with status badges
- Search tab: filter by name, category, or pharmacy
- Alerts tab: medicines running low or out

### pages/1_Pharmacist_Dashboard.py — Pharmacist login & stock management
- Login with pharmacy name + 4-digit PIN (auto-registers first time)
- Add/remove medicines, update quantities with +/− buttons
- Set exact GPS coordinates so your pin appears on the user map
- Map preview shows exactly how your pin looks
- Alerts tab shows your own low-stock medicines

---

## FILE STRUCTURE
```
pharmtrack_streamlit/
  app.py                          ← User app (main page)
  pages/
    1_Pharmacist_Dashboard.py     ← Pharmacist dashboard
  data/
    pharmdata.json                ← Shared medicine + pharmacy data
    pharma_auth.json              ← Pharmacist login credentials
  requirements.txt
  README.md
```

---

## WHY FOLIUM AND NOT LEAFLET?
Streamlit embeds content inside an iframe sandbox that blocks:
- navigator.geolocation (GPS)
- External JS libraries like Leaflet loaded via <script> tags
- localStorage

Folium renders maps server-side using Python and injects safe HTML —
it works perfectly inside Streamlit without any sandbox issues.

---

## DEPLOY FOR FREE ON STREAMLIT CLOUD

1. Push this folder to a GitHub repo
2. Go to share.streamlit.io
3. Click "New app" → select your repo → main file: app.py
4. Deploy → get a public URL like https://yourapp.streamlit.app
5. Share the URL with customers!

---

## HOW DATA FLOWS

Pharmacist logs in → adds medicines + sets GPS coordinates
         ↓
Saved to data/pharmdata.json (shared file)
         ↓
User opens app.py → reads same JSON file
         ↓
Folium map shows pharmacy pins + stock levels in popups

On Streamlit Cloud, data resets on redeploy.
For persistent multi-user data, connect to a database:
- Firebase Firestore (free tier)
- Supabase (free tier, PostgreSQL)
- MongoDB Atlas (free tier)
