
from storage import load_data, save_data
from notification import show_confirmation, show_warning, show_reminder
from datetime import datetime, timedelta

DOCTOR_FILE = "data/doctors.json"
APPOINTMENT_FILE = "data/appointments.json"


def request_appointment(patient):

    doctors = load_data(DOCTOR_FILE)
    appointments = load_data(APPOINTMENT_FILE)

    if len(doctors) == 0:
        print("\nNo doctors available!")
        return

    print("\nSearch Doctors")
    search_text = input(
        "Enter doctor name or specialization: "
    ).strip().lower()

    if search_text == "":
        print("\nPlease enter a name or specialization!")
        return

    matching_doctors = []

    for doctor in doctors:

        name = doctor.get("name", "").lower()
        specialization = doctor.get("specialization", "").lower()

        if search_text in name or search_text in specialization:
            matching_doctors.append(doctor)

    if len(matching_doctors) == 0:
        print("\nNo matching doctors found!")
        return

    print("\nMatching Doctors")

    for doctor in matching_doctors:
        print("\nDoctor ID:", doctor["doctor_id"])
        print("Name:", doctor["name"])
        print("Specialization:", doctor["specialization"])
        print("Consultation Fee:", doctor["fee"])

    doctor_id = input("\nEnter Doctor ID: ").strip()

    selected_doctor = None

    for doctor in matching_doctors:

        if doctor["doctor_id"] == doctor_id:
            selected_doctor = doctor
            break

    if selected_doctor is None:
        print("\nInvalid Doctor ID!")
        return

    appointment_date = input(
        "Enter date (DD-MM-YYYY): "
    ).strip()

    appointment_time = input(
        "Enter time (HH:MM AM/PM): "
    ).strip()

    reason = input("Enter reason: ").strip()

    if (
        appointment_date == ""
        or appointment_time == ""
        or reason == ""
    ):
        print("\nAll details are required!")
        return

    try:

        appointment_datetime = datetime.strptime(
            appointment_date + " " + appointment_time,
            "%d-%m-%Y %I:%M %p"
        )

        if appointment_datetime <= datetime.now():
            print("\nPlease enter a future date and time!")
            return

        appointment_date = appointment_datetime.strftime("%d-%m-%Y")
        appointment_time = appointment_datetime.strftime("%I:%M %p")

    except ValueError:
        print("\nEnter date as DD-MM-YYYY and time as HH:MM AM/PM!")
        return

    for appointment in appointments:

        if (
            appointment.get("doctor_id") == doctor_id
            and appointment.get("status") == "Confirmed"
        ):

            try:

                existing_datetime = datetime.strptime(
                    appointment["appointment_date"] + " "
                    + appointment["appointment_time"],
                    "%d-%m-%Y %I:%M %p"
                )

                if existing_datetime == appointment_datetime:
                    print("\nDoctor is not available at this time!")
                    return

            except (ValueError, KeyError):
                continue

    for appointment in appointments:

        if (
            appointment.get("patient_id") == patient["patient_id"]
            and appointment.get("doctor_id") == doctor_id
            and appointment.get("status") in ["Pending", "Confirmed"]
        ):

            try:

                existing_datetime = datetime.strptime(
                    appointment["appointment_date"] + " "
                    + appointment["appointment_time"],
                    "%d-%m-%Y %I:%M %p"
                )

                if existing_datetime == appointment_datetime:
                    print("\nYou already have an appointment request for this slot!")
                    return

            except (ValueError, KeyError):
                continue

    appointment_id = "A" + str(len(appointments) + 101)

    print("\n----- Appointment Summary -----")
    print("Appointment ID:", appointment_id)
    print("Patient Name:", patient["name"])
    print("Doctor Name:", selected_doctor["name"])
    print("Specialization:", selected_doctor["specialization"])
    print("Date:", appointment_date)
    print("Time:", appointment_time)
    print("Reason:", reason)
    print("Status: Pending")

    confirmation = input(
        "\nDo you want to submit this appointment? (Y/N): "
    ).strip().lower()

    if confirmation != "y":
        print("\nAppointment request not submitted!")
        return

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

    print("\nAppointment request submitted successfully!")
    print("Appointment ID:", appointment_id)
    print("Status: Pending")

    show_confirmation(
        "Your appointment request has been submitted!\n"
        "Status: Pending"
    )


def view_pending_appointments():

    appointments = load_data(APPOINTMENT_FILE)

    print("\nPending Appointments")

    found = False

    for appointment in appointments:

        if appointment.get("status") == "Pending":

            found = True

            print("\nAppointment ID:", appointment["appointment_id"])
            print("Patient Name:", appointment["patient_name"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Reason:", appointment["reason"])

    if found == False:
        print("\nNo pending appointments!")


def approve_appointment():

    appointments = load_data(APPOINTMENT_FILE)

    view_pending_appointments()

    appointment_id = input(
        "\nEnter Appointment ID to approve: "
    ).strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment.get("appointment_id") == appointment_id
            and appointment.get("status") == "Pending"
        ):
            selected_appointment = appointment
            break

    if selected_appointment is None:
        print("\nInvalid Appointment ID!")
        return

    slot_available = True

    for appointment in appointments:

        if (
            appointment.get("appointment_id") != appointment_id
            and appointment.get("doctor_id") == selected_appointment["doctor_id"]
            and appointment.get("status") == "Confirmed"
        ):

            try:

                existing_datetime = datetime.strptime(
                    appointment["appointment_date"] + " "
                    + appointment["appointment_time"],
                    "%d-%m-%Y %I:%M %p"
                )

                selected_datetime = datetime.strptime(
                    selected_appointment["appointment_date"] + " "
                    + selected_appointment["appointment_time"],
                    "%d-%m-%Y %I:%M %p"
                )

                if existing_datetime == selected_datetime:
                    slot_available = False
                    break

            except (ValueError, KeyError):
                continue

    if slot_available == False:

        selected_appointment["status"] = "Rejected"

        save_data(APPOINTMENT_FILE, appointments)

        print("\nDoctor already has an appointment at this time!")

        show_warning(
            "Appointment rejected! This time slot is already booked."
        )
        return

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


def reject_appointment():

    appointments = load_data(APPOINTMENT_FILE)

    view_pending_appointments()

    appointment_id = input(
        "\nEnter Appointment ID to reject: "
    ).strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment.get("appointment_id") == appointment_id
            and appointment.get("status") == "Pending"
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


def cancel_patient_appointment(patient):

    appointments = load_data(APPOINTMENT_FILE)

    print("\nYour Appointments")

    found = False

    for appointment in appointments:

        if (
            appointment.get("patient_id") == patient["patient_id"]
            and appointment.get("status") in ["Pending", "Confirmed"]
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

    appointment_id = input(
        "\nEnter Appointment ID to cancel: "
    ).strip()

    selected_appointment = None

    for appointment in appointments:

        if (
            appointment.get("appointment_id") == appointment_id
            and appointment.get("patient_id") == patient["patient_id"]
            and appointment.get("status") in ["Pending", "Confirmed"]
        ):
            selected_appointment = appointment
            break

    if selected_appointment is None:
        print("\nInvalid Appointment ID!")
        return

    print("\n----- Cancellation Details -----")
    print("Appointment ID:", selected_appointment["appointment_id"])
    print("Doctor ID:", selected_appointment["doctor_id"])
    print("Date:", selected_appointment["appointment_date"])
    print("Time:", selected_appointment["appointment_time"])
    print("Status:", selected_appointment["status"])

    confirmation = input(
        "\nAre you sure you want to cancel? (Y/N): "
    ).strip().lower()

    if confirmation != "y":
        print("\nAppointment cancellation stopped!")
        return

    selected_appointment["status"] = "Cancelled"
    selected_appointment["reminder_sent"] = True

    save_data(APPOINTMENT_FILE, appointments)

    print("\nAppointment cancelled successfully!")

    show_warning(
        "Your appointment has been cancelled!\n"
        "Appointment ID: " + appointment_id
    )


def view_appointment_history(patient):

    appointments = load_data(APPOINTMENT_FILE)

    print("\nYour Appointment History")

    found = False

    for appointment in appointments:

        if appointment.get("patient_id") == patient["patient_id"]:

            found = True

            print("\nAppointment ID:", appointment["appointment_id"])
            print("Doctor ID:", appointment["doctor_id"])
            print("Date:", appointment["appointment_date"])
            print("Time:", appointment["appointment_time"])
            print("Status:", appointment["status"])

            if appointment.get("status") == "Confirmed":
                print("Token:", appointment["token"])

    if found == False:
        print("\nNo appointment history found!")


def check_appointment_reminders():

    appointments = load_data(APPOINTMENT_FILE)
    current_time = datetime.now()

    reminder_messages = []

    for appointment in appointments:

        if (
            appointment.get("status") == "Confirmed"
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

            except (ValueError, KeyError):
                continue

    save_data(APPOINTMENT_FILE, appointments)

    for message in reminder_messages:
        show_reminder(message)
