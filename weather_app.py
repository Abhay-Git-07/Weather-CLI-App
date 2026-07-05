# ===================================================================
#                         WEATHER CLI APP 🌦️
# ===================================================================
# Project : Weather App
#
# A command-line weather application that fetches
# real-time weather data using OpenWeather API.
#
# ===================================================================
# Features:
#          - Search weather by city name
#          - Real-time API data fetching
#          - Temperature and feels-like temperature
#          - Weather condition and description
#          - Humidity information
#          - Wind speed details
#          - Secure API key handling using .env
#          - Error handling for failed requests
#          - Repeat searches without restarting app
# ===================================================================
# Concepts Practiced:
#          - API handling with requests
#          - JSON data extraction
#          - Nested dictionaries and lists
#          - Environment variables
#          - Exception handling
#          - Functions and code organization
# ====================================================================
# Author : Abhay Chauhan
# ====================================================================


# Import important modules
import requests
import os
from dotenv import load_dotenv

# base_url or the endpoint
base_url = "https://api.openweathermap.org/data/2.5/weather"

# Loading the .env file 
load_dotenv()

# Fetch personal Api key from the file
api_key = os.getenv("OPENWEATHER_API_KEY")


# Fetch the data
def fetch_data():
    city = input("Enter the city : ")

    parameters = {
    "appid": api_key,
    "q": city,
    "units": "metric"
    }

    # Get response from the server
    try:
        response = requests.get(base_url,params=parameters,timeout=15)
        response.raise_for_status()

    except requests.exceptions.RequestException:
        print("Unexpected request error occurred.")
        return
        
    data = response.json()

    return data


# Get data and print it
def main():
    while True: 
        data = fetch_data()

        # Checking for any error 
        if data:    

        # Initiallising what to fetch
            location_name = data["name"]
            temperature = data["main"]["temp"]
            temperature_feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            weather_condition = data["weather"][0]["main"]
            weather_description = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]
            country = data["sys"]["country"]

        # Printing the fetched data
            print("=" * 70)
            print("Weather Condition ☁️\n")
            print(f"Location : {location_name},{country}")
            print(f"Condition : {weather_condition}({weather_description})")
            print(f"Temperature : {temperature}°C")
            print(f"Feels Like : {temperature_feels_like}°C")
            print(f"Humidity : {humidity}%")
            print(f"Wind Speed : {wind_speed} m/s")
            print("=" * 70)


            choice = input("Do you want to check weather for another city?(y/n) ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thanks for using Weather App.")
                return
            else:
                print("Sorry can't process your request.")
                return

        else :
            print("Couldn't fetch the data.")

if __name__ == "__main__":
    main()
