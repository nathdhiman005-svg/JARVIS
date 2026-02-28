"""
Weather, location, and distance commands.
"""

import os
import random
import requests

from config import COMMAND_CONFIRMATIONS, ENV_PATH
from core.speech import Speak


def get_local_location():
    """Detects the user's city based on their IP address."""
    try:
        import geocoder
        g = geocoder.ip('me')
        if g.ok:
            return g.city
        else:
            print("Could not find location from IP.")
            return None
    except Exception as e:
        print(f"Could not determine local location: {e}")
        return None


def get_weather_forecast(location: str):
    """Fetches and speaks a detailed weather and air quality report for a given location."""
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=ENV_PATH)

    api_key = os.getenv("WEATHERAPI_KEY")
    base_url = "https://api.weatherapi.com/v1/forecast.json"

    if not api_key:
        Speak("Sorry boss, the Weather API key is not configured correctly.")
        return

    params = {"key": api_key, "q": location, "days": 1, "aqi": "yes", "alerts": "no"}

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()

        # --- Extract all available data ---

        # Location Data
        location_data = data.get("location", {})
        loc_name = location_data.get('name', 'Unknown Location')
        loc_region = location_data.get('region', '')
        loc_country = location_data.get('country', '')
        loc_time = location_data.get('localtime', '')

        # Current Weather Data
        current_data = data.get("current", {})
        temp_c = current_data.get('temp_c')
        feelslike_c = current_data.get('feelslike_c')
        condition_text = current_data.get('condition', {}).get('text')
        humidity = current_data.get('humidity')
        cloud = current_data.get('cloud')
        pressure_mb = current_data.get('pressure_mb')
        vis_km = current_data.get('vis_km')
        uv_index = current_data.get('uv')

        # Wind Data
        wind_kph = current_data.get('wind_kph')
        wind_dir = current_data.get('wind_dir')
        gust_kph = current_data.get('gust_kph')

        # Forecast for the Day
        forecast_day = data.get("forecast", {}).get("forecastday", [{}])[0]
        day_summary = forecast_day.get('day', {})
        maxtemp_c = day_summary.get('maxtemp_c')
        mintemp_c = day_summary.get('mintemp_c')
        chance_of_rain = day_summary.get('daily_chance_of_rain')
        totalprecip_mm = day_summary.get('totalprecip_mm')

        # Air Quality Data
        aqi_data = current_data.get("air_quality", {})
        pm2_5 = aqi_data.get('pm2_5')
        pm10 = aqi_data.get('pm10')
        us_epa_index = aqi_data.get('us-epa-index')

        aqi_map = {
            1: "Good", 2: "Moderate", 3: "Unhealthy for Sensitive Groups",
            4: "Unhealthy", 5: "Very Unhealthy", 6: "Hazardous"
        }
        aqi_quality = aqi_map.get(us_epa_index, "Unknown")

        # Celestial Data
        astro_data = forecast_day.get('astro', {})
        sunrise = astro_data.get('sunrise')
        sunset = astro_data.get('sunset')
        moon_phase = astro_data.get('moon_phase')

        # --- Print detailed report to console ---
        print("\n" + "=" * 50)
        print(f"WEATHER REPORT FOR: {loc_name}, {loc_region}, {loc_country}")
        print(f"LOCAL TIME: {loc_time}")
        print("=" * 50)

        print("\n--- OVERVIEW ---")
        print(f"Condition: {condition_text}")
        print(f"Day Temperature Range: {mintemp_c}°C to {maxtemp_c}°C")
        print(f"Chance of Rain: {chance_of_rain}% with total precipitation of {totalprecip_mm} mm")

        print("\n--- CURRENT CONDITIONS ---")
        print(f"Temperature: {temp_c}°C (Feels like: {feelslike_c}°C)")
        print(f"Humidity: {humidity}%")
        print(f"Cloud Cover: {cloud}%")
        print(f"Pressure: {pressure_mb} mb")
        print(f"Visibility: {vis_km} km")
        print(f"UV Index: {uv_index}")

        print("\n--- WIND ---")
        print(f"Speed: {wind_kph} km/h from the {wind_dir}")
        print(f"Gusts up to: {gust_kph} km/h")

        print("\n--- AIR QUALITY ---")
        print(f"Overall Quality: {aqi_quality} (US EPA Index: {us_epa_index})")
        print(f"Fine Dust Particles (PM2.5): {pm2_5:.2f} µg/m³")
        print(f"Coarse Dust Particles (PM10): {pm10:.2f} µg/m³")

        print("\n--- CELESTIAL ---")
        print(f"Sunrise: {sunrise}")
        print(f"Sunset: {sunset}")
        print(f"Moon Phase: {moon_phase}")
        print("\n" + "=" * 50 + "\n")

        Speak(random.choice(COMMAND_CONFIRMATIONS))

        spoken_report = (
            f"Here is the detailed weather report for {loc_name}. "
            f"The current condition is {condition_text}. "
            f"The temperature is {temp_c} degrees, feeling like {feelslike_c}. "
            f"The high for today will be {maxtemp_c} and the low will be {mintemp_c}. "
            f"The wind is blowing from the {wind_dir} at {wind_kph} kilometers per hour. "
            f"The air quality is rated as {aqi_quality}. "
            f"The fine dust level, PM2.5, is at {pm2_5:.1f}."
        )
        Speak(spoken_report)

    except requests.exceptions.HTTPError:
        error_message = response.json().get("error", {}).get("message", "an unknown error occurred")
        Speak(f"Sorry boss, I couldn't get the weather. The service reported: {error_message}")
    except requests.exceptions.RequestException:
        Speak("Sorry boss, I'm having trouble connecting to the weather service.")


def handle_weather(data):
    """Parses the weather command to extract a location and fetches the forecast."""
    location = "Howrah"  # Default location
    if "in" in data:
        location = data.split("in")[-1].strip()
    elif "for" in data:
        location = data.split("for")[-1].strip()
    elif data.strip() == "what's the weather" or data.strip() == "how's the weather":
        print("No city specified, detecting local area...")
        local = get_local_location()
        if local:
            location = local
        else:
            Speak("I couldn't detect your local city. I'll get the weather for Howrah instead.")

    get_weather_forecast(location)


def tell_current_location():
    """Tells the user their current location based on IP address."""
    Speak("Detecting your current location.")
    try:
        import geocoder
        g = geocoder.ip('me')
        if g.ok:
            city = g.city
            state = g.state
            country = g.country
            location_string = f"Boss, it appears we are currently in {city}, {state}, in {country}."
            print(f"Location Found: {city}, {state}, {country}")
            Speak(location_string)
        else:
            Speak("Sorry boss, I'm having trouble pinpointing our exact location right now.")
    except Exception as e:
        print(f"Could not determine location: {e}")
        Speak("Sorry boss, I'm unable to connect to the location service.")


def calculate_distance(command: str):
    """Calculates the distance between two cities mentioned in the command."""
    from geopy.geocoders import Nominatim
    from geopy.distance import great_circle
    import re

    try:
        match = re.search(r'between (.*) and (.*)', command)
        if not match:
            Speak("Please phrase the command as 'distance between city one and city two'.")
            return

        city1_name = match.group(1).strip()
        city2_name = match.group(2).strip()
        Speak(f"Calculating the distance between {city1_name} and {city2_name}.")

        geolocator = Nominatim(user_agent="jarvis_assistant")

        location1 = geolocator.geocode(city1_name)
        if not location1:
            Speak(f"Sorry, I couldn't find the location for {city1_name}.")
            return

        location2 = geolocator.geocode(city2_name)
        if not location2:
            Speak(f"Sorry, I couldn't find the location for {city2_name}.")
            return

        coords1 = (location1.latitude, location1.longitude)
        coords2 = (location2.latitude, location2.longitude)

        distance_km = great_circle(coords1, coords2).kilometers

        Speak(f"The distance between {city1_name} and {city2_name} is approximately "
              f"{int(distance_km)} kilometers as the crow flies.")

    except Exception as e:
        print(f"Error in distance calculation: {e}")
        Speak("Sorry boss, I encountered an error while calculating the distance.")
