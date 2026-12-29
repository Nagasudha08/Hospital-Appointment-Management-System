import json
def load_data(file_path):

    try:

        with open(file_path, "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(
                file_path + " must contain a JSON list."
            )

        return data

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as error:

        print("\nError: Invalid or empty JSON file:", file_path)

        raise ValueError(
            "Please correct the JSON file before continuing."
        ) from error

    except OSError as error:

        print("\nUnable to read file:", error)
        raise


def save_data(file_path, data):

    try:

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    except (OSError, TypeError) as error:

        print("\nUnable to save data:", error)
