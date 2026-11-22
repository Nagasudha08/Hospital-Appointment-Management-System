
import json


# Function to load data from JSON file
def load_data(file_path):

    try:
        with open(file_path, "r") as file:
            data = json.load(file)

        return data

    except FileNotFoundError:
        return []


# Function to save data into JSON file
def save_data(file_path, data):

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)
