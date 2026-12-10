import requests


# Function to get weather information
def get_weather(city):

    # API URL for city search
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        # Fetch city coordinates
        geo_response = requests.get(
            geo_url,
            params=geo_params,
            timeout=10
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        # Check if city exists
        if not geo_data.get("results"):
            print("\nCity not found! Please enter a valid city name.")
            return

        # Get city details
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "Unknown")

        # Weather API URL
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m",
            "timezone": "auto"
        }

        # Fetch current weather
        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Extract weather details
        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        updated_time = current["time"]

        # Display weather report
        print("\n========== WEATHER REPORT ==========")
        print(f"City        : {city_name}, {country}")
        print(f"Temperature : {temperature} °C")
        print(f"Humidity    : {humidity} %")
        print(f"Updated at  : {updated_time}")
        print("====================================")

    except requests.exceptions.RequestException as error:
        print("\nUnable to fetch weather information.")
        print("Error:", error)

    except (KeyError, IndexError, ValueError):
        print("\nUnable to process weather data.")


# Main program
print("====================================")
print("         WELCOME TO WEATHER APP     ")
print("====================================")

city = input("\nEnter city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a city name.")