"""
geocoding.py
Live address search backed by the free Nominatim (OpenStreetMap) API.

Nominatim's usage policy requires a descriptive User-Agent and asks that you
don't hammer the endpoint with a request on every keystroke — the
streamlit-searchbox component already debounces input for us, so normal
typing speed stays well within the ~1 request/second guideline. For heavy
production traffic, consider self-hosting Nominatim or upgrading to a paid
geocoding provider (Google Places, LocationIQ, Mapbox).
"""

import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {
    # Nominatim requires a real, identifying User-Agent per their usage policy.
    "User-Agent": "CosmicGuidanceBookingApp/1.0 (contact: your-email@example.com)"
}


def search_locations(searchterm: str):
    """
    Query Nominatim for a place name and return a list of
    (display_label, (lat, lon, display_name)) tuples, formatted for
    streamlit-searchbox's `search_function` contract.
    """
    if not searchterm or len(searchterm.strip()) < 3:
        return []

    params = {
        "q": searchterm,
        "format": "json",
        "addressdetails": 1,
        "limit": 6,
    }

    try:
        response = requests.get(
            NOMINATIM_URL, params=params, headers=HEADERS, timeout=5
        )
        response.raise_for_status()
        results = response.json()
    except (requests.RequestException, ValueError):
        return []

    options = []
    for place in results:
        label = place.get("display_name", "")
        lat = float(place["lat"])
        lon = float(place["lon"])
        options.append((label, (lat, lon, label)))

    return options
