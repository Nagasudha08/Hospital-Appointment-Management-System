
from tkinter import Tk, messagebox


# Function to show confirmation popup
def show_confirmation(message):

    root = Tk()
    root.withdraw()

    messagebox.showinfo("Appointment Confirmation", message)

    root.destroy()


# Function to show warning popup
def show_warning(message):

    root = Tk()
    root.withdraw()

    messagebox.showwarning("Appointment Warning", message)

    root.destroy()


# Function to show appointment reminder popup
def show_reminder(message):

    root = Tk()
    root.withdraw()

    messagebox.showinfo("Appointment Reminder", message)

    root.destroy()
