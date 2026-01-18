"""
Part 5: Real-World APIs - Weather & Crypto Dashboard
====================================================
Difficulty: Advanced

Learn:
- Working with multiple real APIs
- Data formatting and presentation
- Building a simple CLI dashboard
- Using environment variables for API keys (optional)
"""
import requests
from datetime import datetime
import json
import os

# -----------------------------
# City coordinates (latitude, longitude)
# -----------------------------
CITIES = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "hyderabad": (17.3850, 78.4867),
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
    "sydney": (-33.8688, 151.2093),
    "paris": (48.8566, 2.3522),
    "berlin": (52.5200, 13.4050),
    "singapore": (1.3521, 103.8198),
}

# -----------------------------
# Popular cryptocurrencies
# -----------------------------
CRYPTO_IDS = {
    "bitcoin": "btc-bitcoin",
    "ethereum": "eth-ethereum",
    "dogecoin": "doge-dogecoin",
    "cardano": "ada-cardano",
    "solana": "sol-solana",
    "ripple": "xrp-xrp",
    "polkadot": "dot-polkadot",
    "litecoin": "ltc-litecoin",
}


# -----------------------------
# Weather API
# -----------------------------
def get_weather(city_name, use_openweathermap=False):
    """
    Fetch weather data.
    If use_openweathermap=True, fetch from OpenWeatherMap using API key.
    Otherwise, use Open-Meteo (free, no key).
    """
    city_lower = city_name.lower().strip()

    if use_openweathermap:
        api_key = os.environ.get("OPENWEATHER_API_KEY")
        if not api_key:
            print("Error: Set OPENWEATHER_API_KEY in your environment variables.")
            return None

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {"q": city_name, "appid": api_key, "units": "metric"}
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"OpenWeatherMap Error: {e}")
            return None

    if city_lower not in CITIES:
        print(f"\nCity '{city_name}' not found. Available: {', '.join(CITIES.keys())}")
        return None

    lat, lon = CITIES[city_lower]
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current_weather": True, "timezone": "auto"}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Open-Meteo Error: {e}")
        return None


def display_weather(city_name, use_openweathermap=False):
    data = get_weather(city_name, use_openweathermap)
    if not data:
        return

    if use_openweathermap:
        main = data.get("main", {})
        wind = data.get("wind", {})
        print(f"\n{'='*40}\nWeather in {city_name.title()} (OpenWeatherMap)\n{'='*40}")
        print(f"Temperature: {main.get('temp')}°C")
        print(f"Humidity: {main.get('humidity')}%")
        print(f"Wind Speed: {wind.get('speed')} m/s")
    else:
        current = data["current_weather"]
        print(f"\n{'='*40}\nWeather in {city_name.title()} (Open-Meteo)\n{'='*40}")
        print(f"Temperature: {current['temperature']}°C")
        print(f"Wind Speed: {current['windspeed']} km/h")
        print(f"Wind Direction: {current['winddirection']}°")


# -----------------------------
# Crypto API
# -----------------------------
def get_crypto_price(coin_name):
    coin_lower = coin_name.lower().strip()
    coin_id = CRYPTO_IDS.get(coin_lower, coin_lower)
    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Crypto Error: {e}")
        return None


def display_crypto(coin_name):
    data = get_crypto_price(coin_name)
    if not data:
        print(f"Coin '{coin_name}' not found. Available: {', '.join(CRYPTO_IDS.keys())}")
        return

    usd = data["quotes"]["USD"]
    print(f"\n{'='*40}\n{data['name']} ({data['symbol']})\n{'='*40}")
    print(f"Price: ${usd['price']:,.2f}")
    print(f"Market Cap: ${usd['market_cap']:,.0f}")
    print(f"24h Volume: ${usd['volume_24h']:,.0f}")
    print(f"1h Change: {usd['percent_change_1h']:+.2f}%")
    print(f"24h Change: {usd['percent_change_24h']:+.2f}%")
    print(f"7d Change: {usd['percent_change_7d']:+.2f}%")


def compare_cryptos(coin_list):
    """Compare multiple cryptos in a table."""
    print(f"\n{'='*55}\nCrypto Price Comparison\n{'='*55}")
    print(f"{'Name':<15}{'Price':<15}{'Market Cap':<20}{'24h Change'}")
    print("-"*55)
    for coin in coin_list:
        data = get_crypto_price(coin)
        if not data:
            continue
        usd = data["quotes"]["USD"]
        print(f"{data['name']:<15}${usd['price']:>12,.2f}  ${usd['market_cap']:>15,.0f}  {usd['percent_change_24h']:+.2f}%")
    print("="*55)


def top_cryptos(limit=5):
    url = "https://api.coinpaprika.com/v1/tickers"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()[:limit]
    except requests.RequestException as e:
        print(f"Error: {e}")
        return None


def display_top_cryptos():
    data = top_cryptos()
    if not data:
        return
    print(f"\n{'='*55}\nTop 5 Cryptos by Market Cap\n{'='*55}")
    print(f"{'Rank':<6}{'Name':<15}{'Price':<15}{'24h Change'}")
    for coin in data:
        usd = coin["quotes"]["USD"]
        print(f"{coin['rank']:<6}{coin['name']:<15}${usd['price']:>12,.2f}  {usd['percent_change_24h']:+.2f}%")
    print("="*55)


# -----------------------------
# POST request example
# -----------------------------
def post_example():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "My Post", "body": "Content", "userId": 1}
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print("\nPOST request successful! Response:")
        print(json.dumps(response.json(), indent=2))
    except requests.RequestException as e:
        print(f"POST request failed: {e}")


# -----------------------------
# Save results to JSON file
# -----------------------------
def save_results(filename, data):
    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Results saved to {filename}")
    except Exception as e:
        print(f"Error saving file: {e}")


# -----------------------------
# Dashboard
# -----------------------------
def dashboard():
    print("\n" + "="*50)
    print("   Real-World API Dashboard")
    print(f"   {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)

    while True:
        print("\nOptions:")
        print("1. Check Weather")
        print("2. Check Crypto Price")
        print("3. Compare Multiple Cryptos")
        print("4. View Top 5 Cryptos")
        print("5. Quick Dashboard (Delhi + Bitcoin)")
        print("6. POST Request Example")
        print("7. Save Example Data to JSON")
        print("8. Exit")

        choice = input("\nSelect (1-8): ").strip()

        if choice == "1":
            print(f"Available cities: {', '.join(CITIES.keys())}")
            city = input("Enter city name: ")
            display_weather(city)

        elif choice == "2":
            print(f"Available cryptos: {', '.join(CRYPTO_IDS.keys())}")
            coin = input("Enter crypto name: ")
            display_crypto(coin)

        elif choice == "3":
            coins = input("Enter crypto names separated by commas: ").split(",")
            coins = [c.strip() for c in coins]
            compare_cryptos(coins)

        elif choice == "4":
            display_top_cryptos()

        elif choice == "5":
            display_weather("delhi")
            display_crypto("bitcoin")

        elif choice == "6":
            post_example()

        elif choice == "7":
            example_data = {
                "weather": get_weather("delhi"),
                "bitcoin": get_crypto_price("bitcoin")
            }
            save_results("results.json", example_data)

        elif choice == "8":
            print("\nGoodbye! Happy coding!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    dashboard()


# --- CHALLENGE EXERCISES ---
#
# Exercise 1: Add more cities to the CITIES dictionary
#             Find coordinates at: https://www.latlong.net/
#
# Exercise 2: Create a function that compares prices of multiple cryptos
#             Display them in a formatted table
#
# Exercise 3: Add POST request example
#             Use: https://jsonplaceholder.typicode.com/posts
#             Send: requests.post(url, json={"title": "My Post", "body": "Content"})
#
# Exercise 4: Save results to a JSON file
#             import json
#             with open("results.json", "w") as f:
#                 json.dump(data, f, indent=2)
#
# Exercise 5: Add API key support for OpenWeatherMap
#             Sign up at: https://openweathermap.org/api
#             Use environment variables:
#             import os
#             api_key = os.environ.get("OPENWEATHER_API_KEY")
