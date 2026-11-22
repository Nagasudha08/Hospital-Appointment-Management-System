
from storage import load_data, save_data

DOCTOR_FILE = "data/doctors.json"


# Function to add a doctor
def add_doctor():

    doctors = load_data(DOCTOR_FILE)

    print("\nAdd Doctor")

    name = input("Enter doctor name: ").strip()
    specialization = input("Enter specialization: ").strip()
    phone = input("Enter phone number: ").strip()
    fee = input("Enter consultation fee: ").strip()

    if (
        name == "" or specialization == ""
        or phone == "" or fee == ""
    ):
        print("\nAll details are required!")
        return

    if not phone.isdigit() or len(phone) != 10:
        print("\nEnter a valid 10-digit phone number!")
        return

    try:
        fee = float(fee)

        if fee < 0:
            print("\nFee cannot be negative!")
            return

    except ValueError:
        print("\nEnter a valid consultation fee!")
        return

    # Generate doctor ID
    doctor_id = "D" + str(len(doctors) + 101)

    doctor = {
        "doctor_id": doctor_id,
        "name": name,
        "specialization": specialization,
        "phone": phone,
        "fee": fee
    }

    doctors.append(doctor)

    save_data(DOCTOR_FILE, doctors)

    print("\nDoctor added successfully!")
    print("Doctor ID:", doctor_id)


# Function to view all doctors
def view_doctors():

    doctors = load_data(DOCTOR_FILE)

    print("\nAvailable Doctors")

    if len(doctors) == 0:
        print("\nNo doctors available!")
        return

    for doctor in doctors:

        print("\nDoctor ID:", doctor["doctor_id"])
        print("Name:", doctor["name"])
        print("Specialization:", doctor["specialization"])
        print("Phone:", doctor["phone"])
        print("Consultation Fee:", doctor["fee"])
