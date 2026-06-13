import os

from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_groq import ChatGroq

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


def search_restaurants(city):

    result = client.search(
        query=f"Best restaurants in {city}",
        max_results=5
    )

    content = ""

    for item in result["results"]:

        content += item["title"] + "\n"

        if "content" in item:
            content += item["content"] + "\n\n"

    prompt = f"""
    Extract only actual restaurant names from the text below.

    Rules:
    - Return only restaurant names.
    - One restaurant per line.
    - Do not return article titles.
    - Do not add numbering.
    - Do not add explanations.

    Text:
    {content}
    """

    restaurants = llm.invoke(prompt).content

    return restaurants