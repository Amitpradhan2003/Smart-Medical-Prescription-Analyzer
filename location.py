import urllib

# Fallback when no location is provided (generic pharmacy search)
DEFAULT_PHARMACY_MAP_URL = "https://www.google.com/maps/search/nearby+pharmacies"


def get_location(location):
    """Build a Google Maps URL for nearby pharmacies. Returns a fallback URL if location is missing or invalid."""
    # No location or not a dict → use fallback
    if not location or not isinstance(location, dict):
        return DEFAULT_PHARMACY_MAP_URL

    latitude = location.get("latitude")
    longitude = location.get("longitude")

    if latitude is None or longitude is None:
        return DEFAULT_PHARMACY_MAP_URL

    # Coerce to float (frontend may send numbers; JSON can make them float/int)
    try:
        lat = float(latitude)
        lng = float(longitude)
    except (TypeError, ValueError):
        return DEFAULT_PHARMACY_MAP_URL

    # Validate coordinate ranges
    if not (-90 <= lat <= 90 and -180 <= lng <= 180):
        return DEFAULT_PHARMACY_MAP_URL

    search_query = "nearby pharmacies"
    encoded_query = urllib.parse.quote(search_query)
    # Zoom 15 (no "z" suffix) is standard in Google Maps URLs
    return f"https://www.google.com/maps/search/{encoded_query}/@{lat},{lng},15z"
