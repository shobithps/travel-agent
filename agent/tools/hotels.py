"""Hotel lookup tool. Currently mocked — swap the body of find_hotels with a
real provider (Amadeus, Booking via RapidAPI, etc.) without changing the
signature or the agent."""

from langchain_core.tools import tool

_MOCK_HOTELS: dict[str, list[dict]] = {
    "goa": [
        {"name": "Cidade de Goa - IHCL SeleQtions", "area": "Vainguinim Beach",
         "price_per_night": 6500, "rating": 4.4, "tags": ["beach", "pool", "south"]},
        {"name": "The Postcard Velha", "area": "Old Goa",
         "price_per_night": 9500, "rating": 4.7, "tags": ["boutique", "quiet"]},
        {"name": "Treebo Trend Sea Crown", "area": "Calangute",
         "price_per_night": 2200, "rating": 4.0, "tags": ["budget", "north"]},
        {"name": "FabHotel Calangute Grand", "area": "Calangute",
         "price_per_night": 1800, "rating": 3.9, "tags": ["budget", "north"]},
        {"name": "Zostel Goa", "area": "Anjuna",
         "price_per_night": 900, "rating": 4.2, "tags": ["hostel", "backpacker"]},
        {"name": "La Cabana Beach & Spa", "area": "Ashvem",
         "price_per_night": 4800, "rating": 4.3, "tags": ["beach", "mid-range"]},
    ],
    "pondicherry": [
        {"name": "Palais de Mahe", "area": "White Town",
         "price_per_night": 7200, "rating": 4.6, "tags": ["heritage", "boutique"]},
        {"name": "Maison Perumal - CGH Earth", "area": "Tamil Quarter",
         "price_per_night": 6800, "rating": 4.5, "tags": ["heritage", "quiet"]},
        {"name": "The Promenade", "area": "Beach Road",
         "price_per_night": 5500, "rating": 4.2, "tags": ["seafront"]},
        {"name": "FabHotel Tranquil", "area": "Heritage Town",
         "price_per_night": 1700, "rating": 3.8, "tags": ["budget"]},
    ],
    "jaipur": [
        {"name": "Samode Haveli", "area": "Old City",
         "price_per_night": 12000, "rating": 4.7, "tags": ["heritage", "luxury"]},
        {"name": "Pearl Palace Heritage", "area": "Hathroi Fort",
         "price_per_night": 3200, "rating": 4.6, "tags": ["heritage", "mid-range"]},
        {"name": "Zostel Jaipur", "area": "Bani Park",
         "price_per_night": 800, "rating": 4.3, "tags": ["hostel", "backpacker"]},
    ],
}


@tool
def find_hotels(city: str, max_price_per_night: int = 5000) -> list[dict]:
    """Find hotels in a city under a given per-night price cap (INR).

    Args:
        city: City name, e.g. "Goa", "Pondicherry", "Jaipur".
        max_price_per_night: Maximum INR per night. Defaults to 5000.

    Returns:
        A list of hotel dicts with keys: name, area, price_per_night, rating, tags.
        Empty list if the city is unknown or no hotels fit the budget.
    """
    city_key = city.lower().strip()
    hotels = _MOCK_HOTELS.get(city_key, [])
    return [h for h in hotels if h["price_per_night"] <= max_price_per_night]
