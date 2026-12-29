from storage import load_data
from doctor import add_doctor, view_doctors

from appointment import (
    view_pending_appointments,
    approve_appointment,
    reject_appointment,
    check_appointment_reminders
)

RECEPTIONIST_FILE = "data/receptionist.json"
DOCTOR_FILE = "data/doctors.json"
PATIENT_FILE = "data/patients.json"
APPOINTMENT_FILE = "data/appointments.json"


def receptionist_dashboard():

    doctors = load_data(DOCTOR_FILE)
    patients = load_data(PATIENT_FILE)
    appointments = load_data(APPOINTMENT_FILE)

    pending_count = 0
    confirmed_count = 0
    cancelled_count = 0

    for appointment in appointments:

        status = appointment.get("status")

        if status == "Pending":
            pending_count += 1

        elif status == "Confirmed":
            confirmed_count += 1

        elif status == "Cancelled":
            cancelled_count += 1

    print("\n========== RECEPTIONIST DASHBOARD ==========")

    print("\nTotal Doctors:", len(doctors))
    print("Total Patients:", len(patients))
    print("Pending Appointments:", pending_count)
    print("Confirmed Appointments:", confirmed_count)
    print("Cancelled Appointments:", cancelled_count)

    print("\n============================================")


def receptionist_menu():

    receptionist_dashboard()

    while True:

        check_appointment_reminders()

        print("\nReceptionist Menu")
        print("1. View Dashboard")
        print("2. Add Doctor")
        print("3. View Doctors")
        print("4. View Pending Appointments")
        print("5. Approve Appointment")
        print("6. Reject Appointment")
        print("7. Logout")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            receptionist_dashboard()

        elif choice == "2":
            add_doctor()
            receptionist_dashboard()

        elif choice == "3":
            view_doctors()

        elif choice == "4":
            view_pending_appointments()

        elif choice == "5":
            approve_appointment()
            receptionist_dashboard()

        elif choice == "6":
            reject_appointment()
            receptionist_dashboard()

        elif choice == "7":
            print("\nReceptionist logged out!")
            break

        else:
            print("\nInvalid choice! Please try again.")


def receptionist_login():

    receptionists = load_data(RECEPTIONIST_FILE)

    username = input(
        "\nEnter receptionist username: "
    ).strip()

    password = input(
        "Enter receptionist password: "
    ).strip()

    for receptionist in receptionists:

        if (
            receptionist.get("username") == username
            and receptionist.get("password") == password
        ):

            print("\nReceptionist login successful!")

            receptionist_menu()
            return

    print("\nInvalid receptionist username or password!")
