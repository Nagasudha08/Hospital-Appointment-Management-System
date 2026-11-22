
from patient import register_patient, patient_login
from receptionist import receptionist_login
from doctor import view_doctors

from appointment import (
    request_appointment,
    view_appointment_history,
    cancel_patient_appointment,
    check_appointment_reminders
)


# Function for patient menu
def patient_menu(patient):

    while True:

        # Check appointment reminders
        check_appointment_reminders()

        print("\nPatient Menu")
        print("1. View Doctors")
        print("2. Book Appointment")
        print("3. Appointment History")
        print("4. Cancel Appointment")
        print("5. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_doctors()

        elif choice == "2":
            request_appointment(patient)

        elif choice == "3":
            view_appointment_history(patient)

        elif choice == "4":
            cancel_patient_appointment(patient)

        elif choice == "5":
            print("\nPatient logged out!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Function for main menu
def main_menu():

    while True:

        # Check appointment reminders
        check_appointment_reminders()

        print("\nHospital Appointment Management System")
        print("1. Patient Registration")
        print("2. Patient Login")
        print("3. Receptionist Login")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register_patient()

        elif choice == "2":

            patient = patient_login()

            if patient is not None:
                patient_menu(patient)

        elif choice == "3":
            receptionist_login()

        elif choice == "4":
            print("\nThank you for using our system!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Start the application
main_menu()
