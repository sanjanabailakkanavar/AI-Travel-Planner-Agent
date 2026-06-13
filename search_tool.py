import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_places(city):

    result = client.search(
        query=f"Top tourist attractions in {city}",
        max_results=5
    )

    places = []

    for item in result["results"]:
        places.append(item["title"])

    return "\n".join(places)