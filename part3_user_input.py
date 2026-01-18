import requests

# -----------------------------
# User Info with Validation
# -----------------------------
def get_user_info():
    """Fetch user info with input validation."""
    print("=== User Information Lookup ===\n")
    user_id = input("Enter user ID (1-10): ").strip()
    
    if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
        print("Invalid user ID! Enter a number from 1 to 10.")
        return

    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(f"\n--- User #{user_id} Info ---")
        print(f"Name: {data['name']}")
        print(f"Email: {data['email']}")
        print(f"Phone: {data['phone']}")
        print(f"Website: {data['website']}")
    else:
        print(f"\nUser with ID {user_id} not found!")


# -----------------------------
# Search Posts by User
# -----------------------------
def search_posts():
    """Search posts by user ID with validation."""
    print("\n=== Post Search ===\n")
    user_id = input("Enter user ID to see their posts (1-10): ").strip()
    
    if not user_id.isdigit() or not (1 <= int(user_id) <= 10):
        print("Invalid user ID! Enter a number from 1 to 10.")
        return

    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id}
    response = requests.get(url, params=params)
    posts = response.json()

    if posts:
        print(f"\n--- Posts by User #{user_id} ---")
        for i, post in enumerate(posts, 1):
            print(f"{i}. {post['title']}")
    else:
        print("No posts found for this user.")


# -----------------------------
# Cryptocurrency Price Checker
# -----------------------------
def get_crypto_price():
    """Fetch cryptocurrency price based on user input."""
    print("\n=== Cryptocurrency Price Checker ===\n")
    print("Available coins: btc-bitcoin, eth-ethereum, doge-dogecoin")
    coin_id = input("Enter coin ID (e.g., btc-bitcoin): ").lower().strip()

    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        price_usd = data['quotes']['USD']['price']
        change_24h = data['quotes']['USD']['percent_change_24h']

        print(f"\n--- {data['name']} ({data['symbol']}) ---")
        print(f"Price: ${price_usd:,.2f}")
        print(f"24h Change: {change_24h:+.2f}%")
    else:
        print(f"\nCoin '{coin_id}' not found!")
        print("Try: btc-bitcoin, eth-ethereum, doge-dogecoin")


# -----------------------------
# Weather Checker
# -----------------------------
def get_weather():
    """Fetch current weather for a city."""
    print("\n=== Weather Checker ===\n")
    # Sample city coordinates (latitude, longitude)
    cities = {
        "delhi": (28.61, 77.23),
        "mumbai": (19.07, 72.87),
        "bangalore": (12.97, 77.59),
        "chennai": (13.08, 80.27),
        "kolkata": (22.57, 88.36)
    }
    
    city = input("Enter city name (Delhi, Mumbai, Bangalore, Chennai, Kolkata): ").lower().strip()
    
    if city in cities:
        lat, lon = cities[city]
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            temp = data['current_weather']['temperature']
            wind = data['current_weather']['windspeed']
            print(f"\nCurrent weather in {city.title()}:")
            print(f"Temperature: {temp}°C")
            print(f"Wind Speed: {wind} km/h")
        else:
            print("Weather data not available.")
    else:
        print("City not supported. Try one from the list.")


# -----------------------------
# Search Todos by Completion Status
# -----------------------------
def search_todos():
    """Search todos by completion status."""
    print("\n=== Todos Search ===\n")
    status = input("Enter completion status (true/false): ").lower().strip()
    
    if status not in ["true", "false"]:
        print("Invalid input! Enter 'true' or 'false'.")
        return
    
    url = "https://jsonplaceholder.typicode.com/todos"
    params = {"completed": status}
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        todos = response.json()
        print(f"\n--- Todos with completed={status} ---")
        for todo in todos[:10]:  # print first 10 for brevity
            print(f"{todo['id']}. {todo['title']}")
        print(f"Total todos found: {len(todos)}")
    else:
        print("Failed to fetch todos.")


# -----------------------------
# Main Menu
# -----------------------------
def main():
    print("=" * 40)
    print("  Dynamic API Query Demo")
    print("=" * 40)

    while True:
        print("\nChoose an option:")
        print("1. Look up user info")
        print("2. Search posts by user")
        print("3. Check crypto price")
        print("4. Check weather")
        print("5. Search todos by status")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ")

        if choice == "1":
            get_user_info()
        elif choice == "2":
            search_posts()
        elif choice == "3":
            get_crypto_price()
        elif choice == "4":
            get_weather()
        elif choice == "5":
            search_todos()
        elif choice == "6":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
