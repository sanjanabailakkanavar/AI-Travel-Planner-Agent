from langgraph.graph import StateGraph, END

from state import TripState

from agents import (
    planner_agent,
    weather_agent,
    places_agent,
    hotel_agent,
    restaurant_agent,
    budget_agent,
    itinerary_agent
)

graph = StateGraph(TripState)

# Nodes
graph.add_node("planner", planner_agent)
graph.add_node("weather", weather_agent)
graph.add_node("places", places_agent)
graph.add_node("hotels", hotel_agent)
graph.add_node("restaurants", restaurant_agent)
graph.add_node("budget", budget_agent)
graph.add_node("itinerary", itinerary_agent)

# Entry Point
graph.set_entry_point("planner")

# Flow
graph.add_edge("planner", "weather")
graph.add_edge("weather", "places")
graph.add_edge("places", "hotels")
graph.add_edge("hotels", "restaurants")
graph.add_edge("restaurants", "budget")
graph.add_edge("budget", "itinerary")
graph.add_edge("itinerary", END)

# Compile Graph
app = graph.compile()