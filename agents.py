import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from weather_tool import get_weather
from search_tool import search_places
from hotel_tool import search_hotels
from restaurant_tool import search_restaurants

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


def planner_agent(state):

    print("\n🤖 Planner Agent Running...")

    prompt = f"""
    Extract:

    1. Destination
    2. Number of days

    If destination is a state or region,
    keep the original name.

    Examples:
    Goa -> Goa
    Kerala -> Kerala
    Kashmir -> Kashmir

    Query:
    {state['query']}

    Return exactly:

    Destination: <destination>
    Days: <days>
    """

    result = llm.invoke(prompt).content

    lines = result.split("\n")

    destination = lines[0].replace(
        "Destination:",
        ""
    ).strip()

    days = int(
        lines[1].replace(
            "Days:",
            ""
        ).strip()
    )

    print(f"Destination Extracted: {destination}")
    print(f"Days Extracted: {days}")

    state["destination"] = destination
    state["days"] = days

    return state


def weather_agent(state):

    city_mapping = {
        "Kashmir": "Srinagar",
        "Kerala": "Kochi",
        "Goa": "Panaji",
        "Rajasthan": "Jaipur",
        "Himachal Pradesh": "Shimla",
        "Uttarakhand": "Dehradun",
        "Tamil Nadu": "Chennai",
        "Karnataka": "Bangalore",
        "Maharashtra": "Mumbai"
    }

    destination = state["destination"]

    weather_city = city_mapping.get(
        destination,
        destination
    )

    print(f"\n🌦️ Calling OpenWeather API for {weather_city}...")

    weather = get_weather(weather_city)

    print("\nWeather Data Received:")
    print(weather)

    state["weather"] = weather

    return state


def places_agent(state):

    destination = state["destination"]

    print(f"\n📍 Calling Tavily Places Search for {destination}...")

    places = search_places(destination)

    print("\nPlaces Found:")
    print(places)

    state["places"] = places

    return state


def hotel_agent(state):

    destination = state["destination"]

    print(f"\n🏨 Calling Tavily Hotel Search for {destination}...")

    hotels = search_hotels(destination)

    print("\nHotels Found:")
    print(hotels)

    state["hotels"] = hotels

    return state


def restaurant_agent(state):

    destination = state["destination"]

    print(f"\n🍽️ Calling Tavily Restaurant Search for {destination}...")

    restaurants = search_restaurants(destination)

    print("\nRestaurants Found:")
    print(restaurants)

    state["restaurants"] = restaurants

    return state


def budget_agent(state):

    destination = state["destination"]
    days = state["days"]

    print("\n💰 Budget Agent Running...")

    prompt = f"""
    Estimate budget for a {days}-day trip to {destination}.

    Include:

    - Hotel
    - Food
    - Local Transport
    - Sightseeing

    Give approximate total budget.
    """

    budget = llm.invoke(prompt).content

    print("\nBudget Generated:")
    print(budget)

    state["budget"] = budget

    return state


def itinerary_agent(state):

    print("\n📝 Itinerary Agent Running...")

    prompt = f"""
    You are a professional travel planner.

    Destination:
    {state['destination']}

    Current Weather:
    {state['weather']}

    Tourist Attractions:
    {state['places']}

    Recommended Hotels:
    {state['hotels']}

    Recommended Restaurants:
    {state['restaurants']}

    Budget:
    {state['budget']}

    Create a realistic {state['days']}-day itinerary.

    Rules:

    - Use only the attractions provided.
    - Use only the hotels provided.
    - Use only the restaurants provided.
    - Consider weather conditions.
    - Mention one hotel recommendation.
    - Suggest restaurants for meals.
    - Give transportation tips.
    - Keep it practical and tourist-friendly.

    Format:

    Day 1
    Day 2
    Day 3
    ...

    Also provide:
    - Budget Summary
    - Transportation Tips
    - Weather Advice
    """

    itinerary = llm.invoke(prompt).content

    print("\n✅ Itinerary Generated Successfully!")

    state["itinerary"] = itinerary

    return state