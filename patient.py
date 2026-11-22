
from storage import load_data, save_data

PATIENT_FILE = "data/patients.json"


# Function to register a patient
def register_patient():

    patients = load_data(PATIENT_FILE)

    print("\nPatient Registration")

    name = input("Enter your name: ").strip()
    age = input("Enter your age: ").strip()
    gender = input("Enter your gender: ").strip()
    phone = input("Enter your phone number: ").strip()
    username = input("Create username: ").strip()
    password = input("Create password: ").strip()

    if (
        name == "" or age == "" or gender == ""
        or phone == "" or username == "" or password == ""
    ):
        print("\nAll details are required!")
        return

    # Check whether username already exists
    for patient in patients:

        if patient["username"] == username:
            print("\nUsername already exists!")
            return

    # Generate patient ID
    patient_id = "P" + str(len(patients) + 101)

    patient = {
        "patient_id": patient_id,
        "name": name,
        "age": age,
        "gender": gender,
        "phone": phone,
        "username": username,
        "password": password
    }

    patients.append(patient)

    save_data(PATIENT_FILE, patients)

    print("\nPatient registration successful!")
    print("Patient ID:", patient_id)


# Function for patient login
def patient_login():

    patients = load_data(PATIENT_FILE)

    print("\nPatient Login")

    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    for patient in patients:

        if (
            patient["username"] == username
            and patient["password"] == password
        ):

            print("\nPatient login successful!")
            print("Welcome", patient["name"])

            return patient

    print("\nInvalid username or password!")

    return None
