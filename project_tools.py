import json
import math
import operator
import re
from urllib.parse import urlencode
from urllib.request import urlopen


def calculator(expression):
    """Evaluate one operation. The engine can chain calls for longer problems."""
    number = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
    match = re.fullmatch(rf"\s*({number})\s*([+*/-])\s*({number})\s*", expression)
    if not match:
        raise ValueError("Use two numbers and one of + - * /, for example 12 * 3.")
    left, symbol, right = match.groups()
    operations = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}
    value = operations[symbol](float(left), float(right))
    if not math.isfinite(value):
        raise ValueError("Result exceeds the calculator range.")
    return value


def fetch(url, params):
    with urlopen(url + "?" + urlencode(params), timeout=15) as response:
        return json.load(response)


def weather(city, request=fetch):
    places = request("https://geocoding-api.open-meteo.com/v1/search",
                     {"name": city.strip(), "count": 1}).get("results", [])
    if not places:
        raise ValueError("City not found. Check the spelling.")
    place = places[0]
    report = request("https://api.open-meteo.com/v1/forecast",
                     {"latitude": place["latitude"], "longitude": place["longitude"],
                      "current": "temperature_2m"})
    return {"city": place["name"], "country": place.get("country", ""),
            "temperature": report["current"]["temperature_2m"],
            "unit": report["current_units"]["temperature_2m"]}
