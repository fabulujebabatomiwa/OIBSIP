"""Tkinter window for the BMI Calculator."""

import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

from bmi_chart import show_trend
from bmi_db import get_records, init_db, save_record
from bmi_logic import calculate_bmi, classify_bmi, parse_number

COLOURS = {
    "Underweight": "blue",
    "Normal": "green",
    "Overweight": "darkorange",
    "Obese": "red",
}


def calculate():
    """Validate the inputs, show the BMI and save the record."""
    name = name_entry.get().strip()
    try:
        if not name:
            raise ValueError("Please enter a name.")
        weight = parse_number(weight_entry.get(), "Weight (kg)", 2, 500)
        height = parse_number(height_entry.get(), "Height (m)", 0.5, 3)
    except ValueError as error:
        result_label.config(text=str(error), foreground="red")
        return

    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)
    result_label.config(
        text=f"BMI: {bmi:.2f} ({category})",
        foreground=COLOURS[category],
    )

    try:
        save_record(name, weight, height, bmi, category)
    except sqlite3.Error as error:
        messagebox.showerror("Database error", f"Could not save the record:\n{error}")


def view_trend():
    """Show the BMI chart for the name in the input box."""
    name = name_entry.get().strip()
    if not name:
        result_label.config(text="Please enter a name.", foreground="red")
        return

    try:
        records = get_records(name)
    except sqlite3.Error as error:
        messagebox.showerror("Database error", f"Could not read records:\n{error}")
        return

    if not records:
        messagebox.showinfo("No records", f"No records found for {name}.")
        return

    show_trend(root, name, records)


def add_field(label, row):
    """Create a labelled input box and return it."""
    ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=5)
    entry = ttk.Entry(frame)
    entry.grid(row=row, column=1, pady=5)
    return entry


root = tk.Tk()
root.title("BMI Calculator")
root.resizable(False, False)

frame = ttk.Frame(root, padding=20)
frame.grid()

name_entry = add_field("Name:", 0)
weight_entry = add_field("Weight (kg):", 1)
height_entry = add_field("Height (m):", 2)

ttk.Button(frame, text="Calculate and Save", command=calculate).grid(
    row=3, column=0, pady=10
)
ttk.Button(frame, text="Show Trend", command=view_trend).grid(
    row=3, column=1, pady=10
)

result_label = ttk.Label(frame, text="", wraplength=260)
result_label.grid(row=4, column=0, columnspan=2)

try:
    init_db()
except sqlite3.Error as error:
    messagebox.showerror("Database error", f"Could not open the database:\n{error}")

root.bind("<Return>", lambda event: calculate())
name_entry.focus()
root.mainloop()