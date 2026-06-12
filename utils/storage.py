import json
import os

DATABASE = "data/database.json"


def load_data():
    """
    Load data from JSON file.
    """

    if not os.path.exists(DATABASE):
        return []

    try:
        with open(DATABASE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return []


def save_data(data):
    """
    Save data to JSON file.
    """

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)