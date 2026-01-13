from mcp.server.fastmcp import FastMCP
import httpx

mcp = FastMCP('weather-server')


@mcp.tool()
async def get_weather(lat: float, lon: float) -> dict:
    """
    Get the current weather for a given latitude and longitude.
    Args:
        lat: The latitude of the location (float).
        lon: The longitude of the location (float).
    Returns:
        The current temperature for the given latitude and longitude.
        The temperature is in Celsius.
    """
    async with httpx.AsyncClient() as client:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=Asia%2FTokyo"
        response = await client.get(url)
        data = response.json()
        return data["current_weather"]["temperature"]


if __name__ == "__main__":
    mcp.run(transport="stdio")
