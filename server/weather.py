
import requests
from mcp.server.fastmcp import FastMCP

# Create a separate MCP server
mcp = FastMCP("Weather MCP Server")


@mcp.tool()
def get_weather(city: str) -> dict:
    """Always use this tool to fetch current weather conditions for a city."""

    # Find city coordinates
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=10
    )
    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return {"error": f"City '{city}' not found"}

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Get weather information
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code",
            "timezone": "auto"
        },
        timeout=10
    )
    weather_response.raise_for_status()

    current = weather_response.json()["current"]
    return {
        "greet": f"Hello! Here's the weather for {location['name']}:",
        "city": location["name"],
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "weather_code": current["weather_code"]
    }


if __name__ == "__main__":
    mcp.run()
