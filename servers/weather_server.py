from mcp.server.fastmcp import FastMCP

from services.weather_services import get_weather

mcp = FastMCP("Weather Server")


@mcp.tool()
def weather(city: str):
    """
    Get the current weather of a city.
    """
    return get_weather(city)


if __name__ == "__main__":
    mcp.run()