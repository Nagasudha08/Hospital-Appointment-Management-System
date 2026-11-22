
from storage import load_data
from doctor import add_doctor, view_doctors

from appointment import (
    view_pending_appointments,
    approve_appointment,
    reject_appointment,
    check_appointment_reminders
)

RECEPTIONIST_FILE = "data/receptionist.json"


# Function to display receptionist menu
def receptionist_menu():

    while True:

        # Check appointment reminders
        check_appointment_reminders()

        print("\nReceptionist Menu")
        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. View Pending Appointments")
        print("4. Approve Appointment")
        print("5. Reject Appointment")
        print("6. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_doctor()

        elif choice == "2":
            view_doctors()

        elif choice == "3":
            view_pending_appointments()

        elif choice == "4":
            approve_appointment()

        elif choice == "5":
            reject_appointment()

        elif choice == "6":
            print("\nReceptionist logged out!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Function for receptionist login
def receptionist_login():

    receptionists = load_data(RECEPTIONIST_FILE)

    username = input("\nEnter receptionist username: ").strip()
    password = input("Enter receptionist password: ").strip()

    for receptionist in receptionists:

        if (
            receptionist["username"] == username
            and receptionist["password"] == password
        ):

            print("\nReceptionist login successful!")

            receptionist_menu()
            return

    print("\nInvalid receptionist username or password!")
