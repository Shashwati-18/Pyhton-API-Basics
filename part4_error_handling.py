"""
Part 4: Robust Error Handling
=============================
Difficulty: Intermediate+

Learn:
- Try/except blocks for API requests
- Handling network errors
- Timeout handling
- Response validation
"""

import requests
import time
import logging
from requests.exceptions import ConnectionError, Timeout, HTTPError, RequestException

# -----------------------------
# Logging Configuration
# -----------------------------
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# -----------------------------
# Safe API Request with Retry
# -----------------------------
def safe_api_request_with_retry(url, timeout=5, retries=3):
    """Make API request with retry logic and logging."""
    for attempt in range(1, retries + 1):
        try:
            logging.info(f"Attempt {attempt}: Requesting {url}")
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            logging.info(f"Success: {url}")
            return {"success": True, "data": response.json()}

        except (ConnectionError, Timeout, HTTPError, RequestException) as e:
            logging.error(f"Attempt {attempt} failed: {e}")
            if attempt < retries:
                logging.info("Retrying in 1 second...")
                time.sleep(1)
            else:
                return {"success": False, "error": str(e)}

# -----------------------------
# Validate Crypto Response
# -----------------------------
def validate_crypto_data(data):
    """Check if crypto data contains expected keys."""
    if "quotes" in data and "USD" in data["quotes"]:
        return True
    return False

# -----------------------------
# Fetch Crypto Safely
# -----------------------------
def fetch_crypto_safely_with_validation():
    """Fetch crypto price safely with validation and retry."""
    print("\n=== Safe Crypto Price Checker ===\n")
    coin = input("Enter coin (btc-bitcoin, eth-ethereum): ").strip().lower()
    if not coin:
        print("Error: Please enter a coin name.")
        return

    url = f"https://api.coinpaprika.com/v1/tickers/{coin}"
    result = safe_api_request_with_retry(url)

    if result["success"]:
        data = result["data"]
        if validate_crypto_data(data):
            price = data['quotes']['USD']['price']
            change = data['quotes']['USD']['percent_change_24h']
            print(f"\n{data['name']} ({data['symbol']})")
            print(f"Price: ${price:,.2f}")
            print(f"24h Change: {change:+.2f}%")
        else:
            print("Error: Unexpected API response structure.")
    else:
        print(f"Error: {result['error']}")
        print("Tip: Try 'btc-bitcoin' or 'eth-ethereum'")

# -----------------------------
# Demo Error Handling
# -----------------------------
def demo_error_handling():
    print("=== Error Handling Demo ===\n")

    # Test 1: Valid URL
    print("--- Test 1: Valid URL ---")
    result = safe_api_request_with_retry("https://jsonplaceholder.typicode.com/posts/1")
    if result["success"]:
        print(f"Success! Got post: {result['data']['title'][:30]}...")
    else:
        print(f"Failed: {result['error']}")

    # Test 2: 404 Error
    print("\n--- Test 2: Non-existent Resource (404) ---")
    result = safe_api_request_with_retry("https://jsonplaceholder.typicode.com/posts/99999")
    if result["success"]:
        print(f"Success! Data: {result['data']}")
    else:
        print(f"Failed: {result['error']}")

    # Test 3: Invalid domain
    print("\n--- Test 3: Invalid Domain ---")
    result = safe_api_request_with_retry("https://this-domain-does-not-exist-12345.com/api")
    if result["success"]:
        print(f"Success!")
    else:
        print(f"Failed: {result['error']}")

    # Test 4: Timeout simulation
    print("\n--- Test 4: Timeout Simulation ---")
    result = safe_api_request_with_retry("https://httpstat.us/200?sleep=5000", timeout=1)
    if result["success"]:
        print(f"Success!")
    else:
        print(f"Failed: {result['error']}")

# -----------------------------
# JSON Validation Demo
# -----------------------------
def validate_json_response():
    print("\n=== JSON Validation Demo ===\n")
    url = "https://jsonplaceholder.typicode.com/users/1"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        required_fields = ["name", "email", "phone"]
        missing = [f for f in required_fields if f not in data]

        if missing:
            print(f"Warning: Missing fields: {missing}")
        else:
            print("All required fields present!")
            print(f"Name: {data['name']}")
            print(f"Email: {data['email']}")
            print(f"Phone: {data['phone']}")

    except requests.exceptions.JSONDecodeError:
        print("Error: Response is not valid JSON")
    except Exception as e:
        print(f"Error: {e}")

# -----------------------------
# Main Function
# -----------------------------
def main():
    demo_error_handling()
    print("\n" + "=" * 40 + "\n")
    validate_json_response()
    print("\n" + "=" * 40 + "\n")
    fetch_crypto_safely_with_validation()

# -----------------------------
if __name__ == "__main__":
    main()



# --- EXERCISES ---
#
# Exercise 1: Add retry logic - if request fails, try again up to 3 times
#             Hint: Use a for loop and time.sleep() between retries
#
# Exercise 2: Create a function that validates crypto response
#             Check that 'quotes' and 'USD' keys exist before accessing
#
# Exercise 3: Add logging to track all API requests
#             import logging
#             logging.basicConfig(level=logging.INFO)
