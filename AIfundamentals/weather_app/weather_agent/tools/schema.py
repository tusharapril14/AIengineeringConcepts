lookup_weather_schema = {
    "type": "function",
    "function": {
        "name": "lookup_weather",
        "description": "Looks up the current weather for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The name of the location to look up the weather for. e.g., 'New York', 'London', 'Tokyo'.",
                },
            },
            "required": ["location"],
        },
    }
}


TOOL_MENU = [lookup_weather_schema]

def tool_catalog()->list[dict[str,str]]:
    """
    Returns a list of available tools with their names and descriptions.
    """
    return [{"name": tool["function"]["name"], "description": tool["function"]["description"]} for tool in TOOL_MENU]
