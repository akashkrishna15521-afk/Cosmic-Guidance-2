"""
app.py
Cosmic Guidance — premium astrology consultation booking.

Run locally with:
    streamlit run app.py
"""

from datetime import date, time, datetime

import streamlit as st

from style import inject_css, render_divider, ZODIAC_WHEEL_SVG
import database as db
from geocoding import search_locations

try:
    from streamlit_searchbox import st_searchbox
    SEARCHBOX_AVAILABLE = True
except ImportError:
    SEARCHBOX_AVAILABLE = False


# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Cosmic Guidance — Book a Consultation",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="collapsed",
)

inject_css()
db.init_db()

CONSULTATION_TYPES = [
    "Marriage & Relationships",
    "Career & Purpose",
    "General Life Reading",
    "Health & Wellbeing",
    "Other",
]


# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------
st.markdown(st.markdown(
    """
<div class="cg-hero">
    <div class="cg-eyebrow">Cosmic Guidance</div>
    <h1>Your Chart Deserves a Careful Reading</h1>
    <p>Share the details of your birth, and we'll set aside time to read what the sky was doing when you arrived. No rush, no guesswork - just a considered conversation about what you're carrying and where you're headed.</p>
</div>
""", unsafe_allow_html=True
)
    
)


# ---------------------------------------------------------------------------
# Step 01 — Contact details
# ---------------------------------------------------------------------------
render_divider(
    "Step 01",
    "Who Should We Address the Reading To?",
    "So we know how to reach you once your session is confirmed.",
)

full_name = st.text_input("Full name", placeholder="e.g. Ananya Sharma", key="full_name")
col_a, col_b = st.columns(2)
with col_a:
    email = st.text_input("Email address", placeholder="you@example.com", key="email")
with col_b:
    phone = st.text_input("Phone (optional)", placeholder="+91 98765 43210", key="phone")


# ---------------------------------------------------------------------------
# Step 02 — Birth details
# ---------------------------------------------------------------------------
render_divider(
    "Step 02",
    "The Moment You Arrived",
    "Precision matters here — an exact birth time noticeably sharpens the reading.",
)

col_c, col_d = st.columns(2)
with col_c:
    dob = st.date_input(
try:
    from streamlit_searchbox import st_searchbox
    SEARCHBOX_AVAILABLE = True
except ImportError:
    SEARCHBOX_AVAILABLE = False

selected_location = None

if SEARCHBOX_AVAILABLE:
    selected_location = st_searchbox(
        search_locations,
        placeholder="Start typing a city, town, or hospital name…",
        label="Birth location",
        key="birth_location_searchbox",
        clear_on_submit=False
    )
else:
    
    selected_location = st.text_input("Birth location", key="birth_location_fallback")

if selected_location:
    if isinstance(selected_location, tuple):
        lat, lon, display_name = selected_location
        st.session_state["_resolved_location"] = {
            "label": display_name, "lat": lat, "lon": lon
        }
    else:
        st.session_state["_resolved_location"] = {
            "label": selected_location, "lat": None, "lon": None
        }
        

st.caption("Not certain of the exact time? Enter your best estimate and mention it in the notes below.")

selected_location = None
if SEARCHBOX_AVAILABLE:
    selected_location = st_searchbox(
        search_locations,
        placeholder="Start typing a city, town, or hospital name…",
        label="Birth location",
        key="birth_location_searchbox",
        clear_on_submit=False,
    )
else:
    st.warning(
        "Live location autocomplete needs the `streamlit-searchbox` package. "
        "Install it (see requirements.txt) to enable it — using a plain text field for now.",
        icon="⚠️",
    )
    selected_location = st.text_input("Birth location", key="birth_location_fallback") or None

if selected_location:
    if isinstance(selected_location, tuple):
        lat, lon, display_name = selected_location
        st.session_state["_resolved_location"] = {
            "label": display_name, "lat": lat, "lon": lon
        }
    else:
        st.session_state["_resolved_location"] = {
            "label": selected_location, "lat": None, "lon": None
        }


# ---------------------------------------------------------------------------
# Step 03 — Consultation type & notes
# ---------------------------------------------------------------------------
render_divider(
    "Step 03",
    "What Would You Like to Explore?",
    "Choose the focus of your session — we'll tailor the reading accordingly.",
)

consultation_type = st.radio(
    "Consultation focus",
    CONSULTATION_TYPES,
    horizontal=True,
    key="consultation_type",
)

notes = st.text_area(
    "Anything you'd like us to know beforehand? (optional)",
    placeholder="Specific questions, context, or concerns you'd like addressed…",
    key="notes",
    height=100,
)


# ---------------------------------------------------------------------------
# Submit
# ---------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
submitted = st.button("Reserve My Consultation", key="submit_btn")

if submitted:
    resolved = st.session_state.get("_resolved_location")
    errors = []

    if not full_name.strip():
        errors.append("Please share your full name.")
    if not email.strip() or "@" not in email:
        errors.append("Please enter a valid email address.")
    if not dob:
        errors.append("Please select your date of birth.")
    if not birth_time:
        errors.append("Please enter your birth time as precisely as you can.")
    if not resolved or not resolved.get("label"):
        errors.append("Please search for and select your birth location.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        booking_id = db.save_booking(
            {
                "full_name": full_name.strip(),
                "email": email.strip(),
                "phone": phone.strip(),
                "date_of_birth": dob.isoformat(),
                "birth_time": birth_time.strftime("%H:%M"),
                "birth_location": resolved["label"],
                "birth_latitude": resolved.get("lat"),
                "birth_longitude": resolved.get("lon"),
                "consultation_type": consultation_type,
                "notes": notes.strip(),
            }
        )
        st.success(
            f"Thank you, {full_name.strip().split()[0]}. Your request has been "
            f"received (reference #{booking_id:04d}). We'll be in touch by "
            f"email within 24 hours to confirm your session time."
        )
        st.balloons()


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="cg-footer">
        Cosmic Guidance &middot; Readings held in confidence &middot;
        Your details are used only to prepare and schedule your session.
    </div>
    """,
    unsafe_allow_html=True,
)
