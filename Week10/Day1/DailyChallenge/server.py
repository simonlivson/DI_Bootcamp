# server.py - the "WeatherDemo" MCP server: one weather tool and one cities resource.
import logging
import sys
from mcp.server.fastmcp import FastMCP

# Send log messages to stderr, so they never mix with the MCP messages on stdout
logging.basicConfig(level=logging.INFO, stream=sys.stderr)

# Create the MCP server and give it the name "WeatherDemo"
mcp = FastMCP("WeatherDemo")

# Static weather data for the supported cities (the keys are lowercase)
CITY_DATA = {
    "paris": {"temp_c": 21, "condition": "sunny"},
    "london": {"temp_c": 18, "condition": "cloudy"},
    "new york": {"temp_c": 24, "condition": "breezy"},
    "jerusalem": {"temp_c": 16, "condition": "clear"},
    "tokyo": {"temp_c": 12, "condition": "rainy"},
}


# Register "get_weather" as a tool the client can call with a city name
@mcp.tool()
def get_weather(city: str) -> dict:
    """Return simple weather info for a supported city."""
    # Clean the city name: remove spaces around it and make it lowercase
    city_key = city.strip().lower()
    # Look the city up in the static data
    weather_data = CITY_DATA.get(city_key)
    # If the city is not supported, send back an error message instead
    if not weather_data:
        return {"error": f"Unsupported city: {city}. Try one of: {', '.join(CITY_DATA)}"}
    # Log which city was asked for
    logging.info("get_weather called for %s", city_key)
    # Send back the city name together with its weather data
    return {"city": city_key, **weather_data}


# Register "cities://list" as a resource the client can read
@mcp.resource("cities://list")
def list_cities() -> str:
    """Return supported cities as newline-separated text."""
    # Log that the list was read
    logging.info("cities://list was read")
    # Join the city names with line breaks, in alphabetical order
    return "\n".join(sorted(CITY_DATA))


if __name__ == "__main__":
    # Start the server loop; by default it listens on STDIO
    mcp.run()
