import requests

def get_weather(city):
    """Fetches real-time weather data for a specific city using the requests library."""
    
    # We use format=j1 to tell the server we want the data back as clean JSON text
    url = f"https://wttr.in/{city}?format=j1"
    
    print(f"\nFetching weather data for '{city}'...")
    
    try:
        # Send a GET request to the server over the internet
        response = requests.get(url, timeout=10)
        
        # Raise an exception if the server responded with an error code (like 404 or 500)
        response.raise_for_status()
        
        # Parse the raw network response text into a Python dictionary
        weather_data = response.json()
        
        # Extract the specific bits of data we care about from the massive dictionary
        current_condition = weather_data['current_condition'][0]
        temp_c = current_condition['temp_C']
        weather_desc = current_condition['weatherDesc'][0]['value']
        humidity = current_condition['humidity']
        
        # Print the results neatly
        print(f"\n🌍 Current Weather in {city.title()}:")
        print(f"🌡️  Temperature: {temp_c}°C")
        print(f"☁️  Condition: {weather_desc}")
        print(f"💧 Humidity: {humidity}%")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the internet. Please check your network connection.")
    except requests.exceptions.HTTPError:
        print(f"❌ Error: Could not find weather data for '{city}'. Please check the spelling.")
    except (KeyError, IndexError):
        print("❌ Error: Received data, but it was not in the expected format.")

def main():
    print("Welcome to your Python Weather Dashboard!")
    
    while True:
        user_city = input("\nEnter a city name (or type 'exit' to quit): ").strip()
        
        if user_city.lower() == 'exit':
            print("Goodbye! Stay warm/cool out there.")
            break
            
        if user_city == "":
            print("Please enter a valid city name.")
            continue
            
        get_weather(user_city)

if __name__ == "__main__":
    main()
