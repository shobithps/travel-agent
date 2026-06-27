"""Pure-Python budget arithmetic exposed as a tool so the LLM can't fumble
the math."""

from langchain_core.tools import tool


@tool
def estimate_budget(
    nights: int,
    hotel_price_per_night: int,
    food_per_day: int,
    local_transport_per_day: int,
    activities_total: int,
    buffer_pct: float = 0.10,
) -> dict:
    """Sum a trip budget in INR with a percentage buffer.

    Args:
        nights: Number of paid hotel nights.
        hotel_price_per_night: Hotel rate per night, INR.
        food_per_day: Estimated daily food spend, INR.
        local_transport_per_day: Daily local transport, INR (cabs, scooter, etc.).
        activities_total: Sum of paid activities / entry fees across the trip.
        buffer_pct: Contingency buffer as a fraction (0.10 == 10%). Defaults to 0.10.

    Returns:
        Dict with each line item and the grand total.
        Food and transport are billed over (nights + 1) days to cover both
        arrival and departure days.
    """
    days = nights + 1
    stay = nights * hotel_price_per_night
    food = days * food_per_day
    transport = days * local_transport_per_day
    subtotal = stay + food + transport + activities_total
    buffer = round(subtotal * buffer_pct)
    return {
        "stay": stay,
        "food": food,
        "transport": transport,
        "activities": activities_total,
        "buffer": buffer,
        "total": subtotal + buffer,
    }
