# Cosmic Guidance — Consultation Booking App

A premium, mobile-first Streamlit app for booking astrology consultations.

## Project structure

```
cosmic_guidance/
├── app.py                       # Main booking page (client-facing)
├── pages/
│   └── 1_Admin_Dashboard.py     # Password-protected dashboard for you
├── style.py                     # Design tokens + CSS injection
├── database.py                  # SQLite persistence (swap for Google Sheets — see below)
├── geocoding.py                 # Nominatim (OpenStreetMap) location search
├── requirements.txt
├── .streamlit/
│   ├── config.toml              # Native Streamlit theme, matches the CSS palette
│   └── secrets.toml.example     # Copy to secrets.toml and set your admin password
├── static/
│   ├── manifest.json            # PWA manifest
│   ├── service-worker.js        # Minimal service worker for installability
│   └── icons/                   # Add icon-192.png and icon-512.png here
├── scripts/
│   └── inject_pwa.py            # Patches Streamlit's HTML to enable "Add to Home Screen"
└── PWA_SETUP.md                 # Full PWA setup instructions and tradeoffs
```

## Quick start

```bash
cd cosmic_guidance
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit .streamlit/secrets.toml and set a real ADMIN_PASSWORD

streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`). The admin
dashboard is available from the sidebar as "Admin Dashboard", or directly at
`http://localhost:8501/Admin_Dashboard`.

A `bookings.db` SQLite file will be created automatically on first run in
the project folder.

## Design system

The look is built around one recurring motif — a thin-line zodiac wheel —
kept quiet everywhere except a large, slowly rotating watermark behind the
hero. Full token reference (colors, type, layout) is documented at the top
of `style.py`. Short version:

- **Colors:** midnight `#0F1030`, indigo `#1A1B4B`, charcoal `#211F2E`, gold
  `#C9A227`, ivory `#F4F0E6`, muted violet `#8B7FB8`
- **Type:** Cormorant Garamond (serif headings) + Manrope (body/labels)
- **Layout:** single-column, numbered three-step form (Contact → Birth
  details → Consultation type), because the booking really is a sequence

To change the palette or fonts, edit the `:root` variables and `@import` at
the top of `style.py` — everything else references those variables.

## Birth location autocomplete

Uses the free Nominatim (OpenStreetMap) API via `geocoding.py`, wired into a
live-typing dropdown with the `streamlit-searchbox` component. No API key
needed. Two things to know:

- Nominatim's usage policy requires a real identifying `User-Agent` — update
  the placeholder email in `geocoding.py`'s `HEADERS` before going live.
- For higher traffic or stricter uptime needs, consider a paid geocoding
  provider (Google Places, LocationIQ, Mapbox) as a drop-in replacement for
  `search_locations()`.

## Switching from SQLite to Google Sheets

`app.py` only ever calls `db.save_booking(...)` — it doesn't know or care
where the data actually goes. To switch backends:

1. `pip install gspread google-auth`
2. Create a Google Cloud service account, enable the Sheets API, download
   its JSON key as `gcp_credentials.json` (add it to `.gitignore`)
3. Share your target Google Sheet with the service account's email address
4. Implement `save_booking_to_gsheet()` in `database.py` (a stub with the
   exact code is already sketched at the bottom of that file)
5. In `app.py`, call that function instead of (or in addition to)
   `db.save_booking(...)`

## Making it installable on phones (PWA)

See **`PWA_SETUP.md`** for the full explanation — Streamlit doesn't support
this out of the box, so that file walks through the two practical
approaches (patching Streamlit's served HTML vs. a reverse-proxy layer) and
what each requires.

## Deploying

Any host that runs a long-lived Python process works: a small VPS with
Docker, Streamlit Community Cloud, Render, Railway, etc. Things to check
before going live:

- Set a strong `ADMIN_PASSWORD` in secrets (not the default in the code)
- Update the Nominatim `User-Agent` contact email in `geocoding.py`
- Put the app behind HTTPS (required for PWA installability and for clients
  to trust the booking form with personal birth data)
- Back up `bookings.db` regularly, or move to Google Sheets/a managed
  database if you want built-in redundancy

## Security notes

The admin password gate in `pages/1_Admin_Dashboard.py` is intentionally
minimal — good enough to keep casual visitors out, not a substitute for real
authentication if this ever handles sensitive client volume at scale.
Before a serious production launch, consider Streamlit's `st.login()` /
OIDC-based authentication, or putting the whole app behind your host's
access controls.
