import requests
import ollama
import os

from langchain.tools import tool


@tool
def web_search(query: str):
    """
    Perform a live web search using Ollama Cloud Web Search API
    
    Input:
        query: search query string

    Output:
        JSON string of the top result (max_results=1)
    """
    response = ollama.web_search(query=query, max_results=1)
    return response.results


@tool
def get_weather(location: str) -> str:
    """
    Get current weather for a location using WeatherAPI.com.
    
    Use for queries about weather, temperature, or conditions in any city.
    Examples: "weather in Paris", "temperature in Tokyo", "is it raining in London"
    
    Args:
        location: City name (e.g., "New York", "London", "Tokyo")
        
    Returns:
        Current weather information including temperature and conditions.
    """
    url = f"http://api.weatherapi.com/v1/current.json?key={os.getenv('WEATHER_API_KEY')}&q={location}&aqi=no"

    response = requests.get(url=url, timeout=10)
    response.raise_for_status()

    data = response.json()

    return data

