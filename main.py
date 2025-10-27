import requests
import json

url = requests.get("https://ultramancards.com/cards.json")
data = url.json()

num_of_cards = len(data["cards"])
print(f"Currently there are: {num_of_cards} cards in the database.")

choice = int(input("Which card would you like to see? enter a card number: "))
if choice > num_of_cards:
    print("Invalid card number!")
else:
    print(json.dumps(data["cards"][choice - 1], indent=2))
