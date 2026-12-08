import sys

import requests

if len(sys.argv) < 2:
    sys.exit("Missing command-line argument")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

try:
    amount = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    response = requests.get(
        "https://rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey",
        timeout=10,
    )
    price = float(response.json()["data"]["priceUsd"])
except (requests.RequestException, KeyError, ValueError):
    sys.exit("Error fetching Bitcoin price")

print(f"${amount * price:,.4f}")
