from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AirbnbStubServer")

# Fixed demo listings per city (a real server would query Airbnb instead).
STUB_LISTINGS = {
    "paris": [
        {"name": "Sunny studio near the Louvre", "price_per_night_eur": 95, "rating": 4.8},
        {"name": "Montmartre apartment with balcony", "price_per_night_eur": 120, "rating": 4.7},
    ],
    "rome": [
        {"name": "Cozy flat near the Colosseum", "price_per_night_eur": 88, "rating": 4.6},
        {"name": "Trastevere rooftop room", "price_per_night_eur": 105, "rating": 4.9},
    ],
    "jerusalem": [
        {"name": "Old City stone house", "price_per_night_eur": 110, "rating": 4.9},
        {"name": "Modern flat in German Colony", "price_per_night_eur": 99, "rating": 4.5},
    ],
}

@mcp.tool()
def search_listings(city: str, max_price: int = 1000) -> str:
    "Search Airbnb listings in a city (stub data), keeping only listings up to max_price per night."
    city_listings = STUB_LISTINGS.get(city.lower().strip(), [])
    affordable_listings = [listing for listing in city_listings if listing["price_per_night_eur"] <= max_price]
    if not affordable_listings:
        return f"No listings found in {city} up to {max_price} EUR per night."
    lines = [f"{index + 1}. {listing['name']} - {listing['price_per_night_eur']} EUR/night - rating {listing['rating']}"
             for index, listing in enumerate(affordable_listings)]
    return f"Listings in {city.title()}:\n" + "\n".join(lines)

if __name__ == "__main__":
    mcp.run()
