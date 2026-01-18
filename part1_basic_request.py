"""
Part 1: Basic GET Request
=========================
Difficulty: Beginner

Learn: How to make a simple GET request and view the response.

We'll use JSONPlaceholder - a free fake API for testing.
"""

import requests

# Exercise 1: Fetch post 5
url = "https://jsonplaceholder.typicode.com/posts/5"
response = requests.get(url)
print("=== Exercise 1: Post 5 ===")
print("Status Code:", response.status_code)
print("Data:", response.json(), "\n")

# Exercise 2: Fetch all users
user_url = "https://jsonplaceholder.typicode.com/users"
user_response = requests.get(user_url)
print("=== Exercise 2: All Users ===")
print("Status Code:", user_response.status_code)
print("Data:", user_response.json(), "\n")

# Exercise 3: Fetch post that doesn't exist
url_invalid = "https://jsonplaceholder.typicode.com/posts/999"
response_invalid = requests.get(url_invalid)
print("=== Exercise 3: Invalid Post ===")
print("Status Code:", response_invalid.status_code)
print("Data:", response_invalid.json())


# --- EXERCISES ---
# Try these on your own:
#
# Exercise 1: Change the URL to fetch post number 5
#             Hint: Change /posts/1 to /posts/5
#
# Exercise 2: Fetch a list of all users
#             URL: https://jsonplaceholder.typicode.com/users
#
# Exercise 3: What happens if you fetch a post that doesn't exist?
#             Try: https://jsonplaceholder.typicode.com/posts/999
