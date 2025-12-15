import requests
import json
from datetime import date, timedelta

# --- API Endpoints and Authentication Details ---
TOKEN_URL = "https://api.eurostar-uat-acc.cloud.sqills.com/oauth/v2/token"
SEARCH_URL = "https://api.eurostar-uat-acc.cloud.sqills.com/api/v2/orientation/journey-search"

# Hardcoded credentials for token retrieval (Authorization: Basic)
# NOTE: This value is required in the Authorization header for the TOKEN request.
BASIC_AUTH_HEADER = "Basic NGxzZ244eDlvenI5MzlvdzM0MjJtYjBxdWJrNzg5Y2ozMXd6azkzMjI3eGl1eWdhOTk6eTEwMWVrOHIzOHMyNGk4cW0wdHU3OTg0bDI3dmY2OHRmcjI2ZWc1anRtNDVlZTJtMnA="

AUTH_PAYLOAD = {
    "grant_type": "https://com.sqills.s3.oauth.agent",
    "username": "e4b.uk.uat",
    "password": "E4b.uk.uat@123"
}


def get_access_token():
    """
    Step 1: Authenticate and retrieve the access token, including required headers.
    """
    print("--- STEP 1: Getting Access Token ---")

    # Headers required for the token request
    token_headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Accept-Language": "en_UK",
        # The specific Authorization header for the token call
        "Authorization": BASIC_AUTH_HEADER
    }

    try:
        response = requests.post(TOKEN_URL, json=AUTH_PAYLOAD, headers=token_headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        token_data = response.json()
        access_token = token_data.get("access_token")

        if access_token:
            print("✅ Access Token successfully retrieved.")
            return access_token
        else:
            print("❌ Error: 'access_token' not found in response.")
            print("Raw Response:", token_data)
            return None

    except requests.exceptions.RequestException as e:
        print(f"❌ An error occurred during token request: {e}")
        return None


def get_user_input():
    """
    Prompts the user for journey search parameters.
    (This function remains largely the same as it handles payload data, not headers)
    """
    print("\n--- STEP 2: Input Journey Search Parameters ---")

    # Set a default date for convenience
    default_date = (date.today() + timedelta(days=60)).strftime("%Y-%m-%d")

    # Get user inputs or use defaults
    contract_code = input("Enter Contract Code (default: E4BAG24611): ") or "E4BAG24611"
    origin = input("Enter Origin Station Code (default: 7015400 - London St P.): ") or "7015400"
    destination = input("Enter Destination Station Code (default: 8727100 - Paris Nord): ") or "8727100"
    departure_date = input(f"Enter Departure Date (YYYY-MM-DD, default: {default_date}): ") or default_date
    product_types_str = input("Enter Product Types (comma-separated, default: ST): ") or "ST"

    product_types = [pt.strip() for pt in product_types_str.split(',') if pt.strip()]

    # Fixed or default values for the payload
    fixed_values = {
        "direction": "outbound",
        "product_families": ["CORP", "PUB"],
        "max_transfers": 1,
        "is_aftersales": False,
        "currency": "GBP",
        "passengers": [
            {"type": "AD"}  # One Adult passenger
        ]
    }

    # Construct the final search payload
    search_payload = {
        "is_aftersales": fixed_values["is_aftersales"],
        "contract_code": contract_code,
        "currency": fixed_values["currency"],
        "passengers": fixed_values["passengers"],
        "travels": [
            {
                "id": "travel_outbound",
                "origin": origin,
                "destination": destination,
                "direction": fixed_values["direction"],
                "departure": departure_date,
                "product_types": product_types,
                "product_families": fixed_values["product_families"],
                "max_transfers": fixed_values["max_transfers"]
            }
        ]
    }

    print(search_payload)
    return search_payload



def search_journeys(token, search_payload):
    """
    Step 3: Use the access token to search for train journeys, including required headers.
    """
    print("\n--- STEP 3: Searching for Journeys ---")

    # Headers required for the search request
    search_headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Accept-Language": "en_UK",
        # The Authorization header using the retrieved Bearer token
        "Authorization": f"Bearer {token}"
    }

    print("Search Headers to be sent:")
    # Only print the type of Authorization to avoid leaking the full token
    print(f"Authorization: Bearer <{len(token)} chars token>")
    print(f"Content-Type: {search_headers['Content-Type']}")
    print("-" * 30)

    try:
        response = requests.post(SEARCH_URL, headers=search_headers, json=search_payload)
        response.raise_for_status()

        journey_data = response.json()
        print("✅ Journey Search Successful.")

        # Display the result (Journeys found)
        print(journey_data)

    except requests.exceptions.RequestException as e:
        print(f"❌ An error occurred during journey search: {e}")
        if 'response' in locals():
            print(f"Server Status Code: {response.status_code}")
            print(f"Server Response Content: {response.text}")


# --- Main execution block ---
if __name__ == "__main__":
    # 1. Get the Access Token
    token = get_access_token()

    if token:
        # 2. Get the Search Parameters from the user
        params = get_user_input()

        # 3. Perform the Journey Search
        search_journeys(token, params)
    else:
        print("\n🛑 Cannot proceed with journey search without a valid access token.")