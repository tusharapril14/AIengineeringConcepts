from .lookup_weather import weather_lookup

TOOL_FUNCTION_MAPPING = {
    "lookup_weather": weather_lookup,
}

__all__ = ["TOOL_FUNCTION_MAPPING", "weather_lookup"]
