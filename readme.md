# AI Travel Planner Agent

## Overview

AI Travel Planner Agent is a Multi-Agent Generative AI application that creates personalized travel itineraries using real-time weather information, tourist attractions, hotel recommendations, restaurant suggestions, and budget estimates.

The project uses LangGraph to orchestrate multiple specialized AI agents that collaborate to generate complete day-wise travel plans and downloadable PDF itineraries.

---

## Features

* Multi-Agent AI workflow
* Real-time weather information
* Tourist attraction recommendations
* Hotel recommendations
* Restaurant recommendations
* Budget estimation
* Day-wise itinerary generation
* PDF itinerary download
* Streamlit-based user interface

---

## Multi-Agent Architecture

The application consists of seven specialized agents:

### Planner Agent

Extracts:

* Destination
* Trip duration

### Weather Agent

Fetches real-time weather information.

### Places Agent

Finds popular tourist attractions.

### Hotel Agent

Recommends hotels and accommodation options.

### Restaurant Agent

Suggests restaurants and dining locations.

### Budget Agent

Estimates:

* Hotel expenses
* Food expenses
* Transportation costs
* Sightseeing costs

### Itinerary Agent

Creates:

* Day-wise itinerary
* Budget summary
* Transportation tips
* Weather advice

---

## Workflow

```text
User Query
    │
    ▼
Planner Agent
    │
    ▼
Weather Agent
    │
    ▼
Places Agent
    │
    ▼
Hotel Agent
    │
    ▼
Restaurant Agent
    │
    ▼
Budget Agent
    │
    ▼
Itinerary Agent
    │
    ▼
PDF Generator
    │
    ▼
Downloadable Travel Plan
```

---

## Project Structure

```text
AI-Travel-Planner-Agent/
│
├── streamlitapp.py
├── agents.py
├── graph.py
├── state.py
│
├── weather_tool.py
├── search_tool.py
├── hotel_tool.py
├── restaurant_tool.py
│
├── pdf_generator.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

---

## Technologies Used

### Frontend

* Streamlit

### AI Frameworks

* LangGraph
* LangChain

### LLM

* Groq API
* Llama 3.3 70B Versatile

### External APIs

* Tavily Search API
* OpenWeather API

### Backend

* Python

### Document Generation

* ReportLab PDF Generator

---

## How It Works

### Step 1

User enters a travel request.

Example:

```text
Plan a 5-day trip to Kashmir
```

### Step 2

The Planner Agent extracts:

* Destination
* Number of travel days

### Step 3

Specialized agents gather:

* Weather information
* Tourist attractions
* Hotels
* Restaurants
* Budget estimates

### Step 4

The Itinerary Agent combines all information and generates a detailed travel plan.

### Step 5

The itinerary is converted into a downloadable PDF document.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Travel-Planner-Agent.git

cd AI-Travel-Planner-Agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

### Run Application

```bash
streamlit run streamlitapp.py
```

---

## Example Output

The generated itinerary includes:

* Day-wise travel plan
* Tourist attractions
* Hotel recommendations
* Restaurant recommendations
* Budget estimation
* Transportation guidance
* Weather advice

---

## Skills Demonstrated

* Agentic AI
* Multi-Agent Systems
* LangGraph
* LangChain
* Large Language Models (LLMs)
* Prompt Engineering
* Workflow Orchestration
* API Integration
* Real-Time Information Retrieval
* PDF Generation
* Streamlit Development

---

## Future Enhancements

* Flight booking integration
* Maps integration
* Expense tracking
* Multi-city travel planning
* Voice-based travel assistant
* Personalized travel preferences
* Mobile application deployment

---

## Author

**Sanjana Bailakkanavar**

Electronics and Communication Engineering Graduate

Interested in Generative AI, Agentic AI, LangGraph, Automation, Embedded Systems, IoT, and Intelligent Decision Support Systems.
