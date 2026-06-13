from typing import TypedDict

class TripState(TypedDict):
    query: str
    destination: str
    days: int
    weather: str
    places: str
    hotels: str
    restaurants: str
    budget: str
    itinerary: str