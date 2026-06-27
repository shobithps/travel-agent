"""Distance / travel-time tool. Mocked with a coarse lookup table for popular
Goa spots; swap the body of get_distance with the Google Distance Matrix API
for production."""

from langchain_core.tools import tool

# Approximate driving distances in km between popular spots in Goa.
_DISTANCE_KM: dict[tuple[str, str], float] = {
    ("calangute", "baga"): 2,
    ("calangute", "anjuna"): 7,
    ("calangute", "vagator"): 9,
    ("calangute", "panjim"): 14,
    ("calangute", "old goa"): 22,
    ("calangute", "fort aguada"): 5,
    ("panjim", "old goa"): 9,
    ("panjim", "dona paula"): 7,
    ("panjim", "miramar"): 3,
    ("anjuna", "vagator"): 3,
    ("anjuna", "chapora fort"): 4,
    ("anjuna", "baga"): 5,
    ("palolem", "panjim"): 70,
    ("palolem", "agonda"): 9,
    ("palolem", "colva"): 35,
    ("colva", "panjim"): 30,
    ("colva", "margao"): 7,
}


def _lookup(a: str, b: str) -> float | None:
    a, b = a.lower().strip(), b.lower().strip()
    if a == b:
        return 0.0
    return _DISTANCE_KM.get((a, b)) or _DISTANCE_KM.get((b, a))


@tool
def get_distance(origin: str, destination: str) -> dict:
    """Approximate distance (km) and drive time (minutes) between two places.

    Args:
        origin: Starting place name, e.g. "Calangute".
        destination: Ending place name, e.g. "Old Goa".

    Returns:
        {"km": float, "minutes": int} on success, or
        {"error": str, "assumed_km": 15, "assumed_minutes": 30} for unknown
        routes so the agent can still proceed with a sensible default.
    """
    km = _lookup(origin, destination)
    if km is None:
        return {
            "error": f"unknown route {origin} -> {destination}",
            "assumed_km": 15,
            "assumed_minutes": 30,
        }
    return {"km": km, "minutes": int(km / 30 * 60)}  # ~30 km/h avg on Goa roads
