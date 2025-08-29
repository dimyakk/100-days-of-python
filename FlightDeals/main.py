import os
import requests
from amadeus import Client

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")
cities = ["BUE","BHZ","RIO","TYO","PAR","MIL","LON","BJS","SAO","WAS"]
origin_location_code = "REC"
date_flight = "2026-01-01"
url = "https://test.api.amadeus.com/v2/shopping/flight-offers"

amadeus = Client(
    client_id=api_key,
    client_secret=api_secret
)

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
}

data = {
    "grant_type": "client_credentials",
    "client_id": api_key,
    "client_secret": api_secret,
}


for city in cities:
    parameters = {
        "originLocationCode": origin_location_code,
        "destinationLocationCode": city,
        "departureDate": date_flight,
        "adults": 1,
        "max": 1,
    }
    try:
        response = amadeus.shopping.flight_offers_search.get(**parameters)

    except Exception as e:
        print(e)
    else:
        price = float(response.data[0]["price"]["total"])
        price = round(price* 6.32,2)
        sheety_url = "https://api.sheety.co/1f47375a997e217f05018c945b0d0a18/flightDeals/flights"
        print(city)
        print(price)

        body = {
            "flight": {
                "ciudad": city,
                "precio": price,
            }
        }

        sheety_token = os.getenv("SHEETY_TOKEN")

        headers = {
            "Authorization": f"Bearer {sheety_token}"
        }

        try:
            response = requests.post(sheety_url, json=body, headers=headers)
            print("Status:", response.status_code)
            print("Response:", response.text)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(e)
