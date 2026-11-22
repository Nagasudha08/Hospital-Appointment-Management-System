
from storage import load_data, save_data
from notification import show_confirmation, show_warning, show_reminder

from datetime import datetime, timedelta

DOCTOR_FILE = "data/doctors.json"
APPOINTMENT_FILE = "data/appointments.json"


# Function to request an appointment
def request_appointment(patient):

    doctors = load_data(DOCTOR_FILE)
    appointments = load_data(APPOINTMENT_FILE)

    if len(doctors) == 0:
        print("\nNo doctors available!")
        return

    print("\nAvailable Doctors")

    for doctor in doctors:
        print("\nDoctor ID:", doctor["doctor_id"])
        print("Name:", doctor["name"])
        print("Specialization:", doctor["specialization"])
        print("Consultation Fee:", doctor["fee"])

    doctor_id = input("\nEnter Doctor ID: ").strip()
    appointment_date = input("Enter date (DD-MM-YYYY): ").strip()
    appointment_time = input("Enter time (10:30 AM): ").strip()
    reason = input("Enter reason: ").strip()

    if (
        doctor_id == "" or appointment_date == ""
        or appointment_time == "" or reason == ""
    ):
        print("\nAll details are required!")
        return

    # Check whether doctor exists
    doctor_found = False

    for doctor in doctors:

        if doctor["doctor_id"] == doctor_id:
            doctor_found = True
            break

    if doctor_found == False:
        print("\nInvalid Doctor ID!")
        return

    # Check date and time
    try:

        appointment_datetime = datetime.strptime(
            appointment_date + " " + appointment_time,
            "%d-%m-%Y %I:%M %p"
        )

        if appointment_datetime <= datetime.now():
            print("\nPlease enter a future date and time!")
            return

    except ValueError:
        print("\nEnter date as DD-MM-YYYY and time as 10:30 AM!")
        return

    # Generate appointment ID
    appointment_id = "A" + str(len(appointments) + 101)

    appointment = {
        "appointment_id": appointment_id,
        "patient_id": patient["patient_id"],
        "patient_name": patient["name"],
        "doctor_id": doctor_id,
        "appointment_date": appointment_date,
        "appointment_time": appointment_time,
        "reason": reason,
        "status": "Pending",
        "token": "",
        "reminder_sent": False
    }

    appointments.append(appointment)

    save_data(APPOINTMENT_FILE, appointments)

    print("\nAppointment request submitted!")
    print("Appointment ID:", appointment_id)
    print("Status: Pending")

    show_confirmation(
        "Your appointment request has been submitted!\nStatus: Pending"
    )


# Function to view pending appointments
def view_pending_appointments():

    appointments = load_data(APPOINTMENT_FILE)

    print("\nPending Appointments")

    found = False

    for appointment in appointments:

        if appointment["status"] == "Pending":

            found = True

            print("\nAppointment ID:", appointment["appointment_id"])
            print("Patient Name:", appointment["patient_name"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Reason:", appointment["reason"])

    if found == False:
        print("\nNo pending appointments!")


# Function to approve an appointment
def approve_appointment():

    appointments = load_data(APPOINTMENT_FILE)

    view_pending_appointments()

    appointment_id = input("\nEnter Appointment ID to approve: ").strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment["appointment_id"] == appointment_id
            and appointment["status"] == "Pending"
        ):
            selected_appointment = appointment
            break

    if selected_appointment is None:
        print("\nInvalid Appointment ID!")
        return

    # Check whether doctor has another appointment at the same time
    slot_available = True

    for appointment in appointments:

        if (
            appointment["doctor_id"] == selected_appointment["doctor_id"]
            and appointment["appointment_date"] == selected_appointment["appointment_date"]
            and appointment["appointment_time"] == selected_appointment["appointment_time"]
            and appointment["status"] == "Confirmed"
        ):
            slot_available = False
            break

    if slot_available == False:

        selected_appointment["status"] = "Rejected"

        save_data(APPOINTMENT_FILE, appointments)

        print("\nDoctor already has an appointment at this time!")

        show_warning("Appointment rejected! This time slot is already booked.")
        return

    # Generate token
    token = "T" + str(len(appointments) + 101)

    selected_appointment["status"] = "Confirmed"
    selected_appointment["token"] = token
    selected_appointment["reminder_sent"] = False

    save_data(APPOINTMENT_FILE, appointments)

    print("\nAppointment approved successfully!")
    print("Token:", token)

    show_confirmation(
        "Your appointment is confirmed!\n\n"
        "Appointment ID: " + appointment_id + "\n"
        "Token: " + token
    )


# Function to reject an appointment
def reject_appointment():

    appointments = load_data(APPOINTMENT_FILE)

    view_pending_appointments()

    appointment_id = input("\nEnter Appointment ID to reject: ").strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment["appointment_id"] == appointment_id
            and appointment["status"] == "Pending"
        ):
            selected_appointment = appointment
            break

    if selected_appointment is None:
        print("\nInvalid Appointment ID!")
        return

    selected_appointment["status"] = "Rejected"

    save_data(APPOINTMENT_FILE, appointments)

    print("\nAppointment rejected successfully!")

    show_warning("Your appointment request has been rejected!")


# Function to cancel patient's own appointment
def cancel_patient_appointment(patient):

    appointments = load_data(APPOINTMENT_FILE)

    print("\nYour Appointments")

    found = False

    for appointment in appointments:

        if (
            appointment["patient_id"] == patient["patient_id"]
            and appointment["status"] in ["Pending", "Confirmed"]
        ):

            found = True

            print("\nAppointment ID:", appointment["appointment_id"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Status:", appointment["status"])

            if appointment["status"] == "Confirmed":
                print("Token:", appointment["token"])

    if found == False:
        print("\nNo appointments available for cancellation!")
        return

    appointment_id = input("\nEnter Appointment ID to cancel: ").strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment["appointment_id"] == appointment_id
            and appointment["patient_id"] == patient["patient_id"]
            and appointment["status"] in ["Pending", "Confirmed"]
        ):
            selected_appointment = appointment
            break

    if selected_appointment is None:
        print("\nInvalid Appointment ID!")
        return

    selected_appointment["status"] = "Cancelled"
    selected_appointment["reminder_sent"] = True

    save_data(APPOINTMENT_FILE, appointments)

    print("\nAppointment cancelled successfully!")

    show_warning(
        "Your appointment has been cancelled!\n"
        "Appointment ID: " + appointment_id
    )


# Function to view appointment history
def view_appointment_history(patient):

    appointments = load_data(APPOINTMENT_FILE)

    print("\nYour Appointment History")

    found = False

    for appointment in appointments:

        if appointment["patient_id"] == patient["patient_id"]:

            found = True

            print("\nAppointment ID:", appointment["appointment_id"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Status:", appointment["status"])

            if appointment["status"] == "Confirmed":
                print("Token:", appointment["token"])

    if found == False:
        print("\nNo appointment history found!")


# Function to check appointment reminders
def check_appointment_reminders():

    appointments = load_data(APPOINTMENT_FILE)
    current_time = datetime.now()

    reminder_messages = []

    for appointment in appointments:

        if (
            appointment["status"] == "Confirmed"
            and appointment.get("reminder_sent", False) == False
        ):

            try:

                appointment_text = (
                    appointment["appointment_date"]
                    + " "
                    + appointment["appointment_time"]
                )

                appointment_datetime = datetime.strptime(
                    appointment_text,
                    "%d-%m-%Y %I:%M %p"
                )

                # Calculate one hour before appointment
                reminder_datetime = appointment_datetime - timedelta(hours=1)

                if reminder_datetime <= current_time < appointment_datetime:

                    appointment["reminder_sent"] = True

                    message = (
                        "Your appointment is in 1 hour!\n\n"
                        "Appointment time: "
                        + appointment_datetime.strftime("%d-%m-%Y %I:%M %p")
                        + "\n"
                        "Reminder time: "
                        + reminder_datetime.strftime("%d-%m-%Y %I:%M %p")
                        + "\n\n"
                        "Doctor ID: " + appointment["doctor_id"] + "\n"
                        "Token: " + appointment["token"]
                    )

                    reminder_messages.append(message)

            except ValueError:
                continue

    # Save reminder status
    save_data(APPOINTMENT_FILE, appointments)

    # Display reminder popups
    for message in reminder_messages:
        show_reminder(message)
