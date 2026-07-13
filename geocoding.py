import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
HEADERS = {
   
    "User-Agent": "CosmicGuidanceBookingApp/1.0 (akashkrishna15521@gmail.com)"
}

def search_locations(searchterm: str):
    """
    Query Nominatim for a place name in India and return search results.
    """
    if not searchterm or len(searchterm.strip()) < 3:
        return []

    params = {
        "q": f"{searchterm}, India",
        "format": "json",
        "addressdetails": 1,
        "limit": 6,
        "countrycodes": "in" 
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
       
        try:
            lat = float(place.get("lat", 0))
            lon = float(place.get("lon", 0))
            options.append((label, (lat, lon, label)))
        except (TypeError, ValueError):
            continue

    return options
