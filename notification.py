from tkinter import Tk, messagebox

def show_confirmation(message):
    root = Tk()
    root.withdraw()
    messagebox.showinfo("Appointment Confirmation", message)
    root.destroy()

def show_warning(message):
    root = Tk()
    root.withdraw()
    messagebox.showwarning("Appointment Warning", message)
    root.destroy()

def show_reminder(message):
    root = Tk()
    root.withdraw()
    messagebox.showinfo("Appointment Reminder", message)
    root.destroy()