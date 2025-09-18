"""
Tutorial 8: Working with APIs — POST Requests, Headers, and Auth

This script shows how to:
- Send HTTP POST requests with headers
- Use authentication (API key or similar)
- Handle responses & errors
- Save the response data into a file (JSON)
"""

import requests
import json
import os

# Example config (in production don't hardcode keys)
API_URL = "https://httpbin.org/post"  # using httpbin for testing
API_KEY = os.getenv("API_KEY", "your_api_key_here")  # try to pick from env

def post_data(payload: dict) -> dict:
    """
    Send a POST request with JSON payload and headers, return the parsed JSON response.
    Raises exceptions on non‑200 status codes.
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    # Check for basic HTTP errors
    if response.status_code != 200:
        raise Exception(f"Error: Received status code {response.status_code} — {response.text}")

    # Parse JSON
    data = response.json()
    return data

def save_response(data: dict, filename: str = "response_output.json"):
    """
    Save the dict data into a JSON file.
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"Saved response to {filename}")

def main():
    # Example payload
    payload = {
        "name": "Adrijan",
        "project": "python-beginners-pt8",
        "features": ["POST", "Auth", "Headers"]
    }

    try:
        resp = post_data(payload)
        print("Response received:")
        print(json.dumps(resp, indent=4))
        save_response(resp)
    except Exception as e:
        print("An error occurred during POST request:")
        print(e)

if __name__ == "__main__":
    main()
