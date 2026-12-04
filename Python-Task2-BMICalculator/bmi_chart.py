"""BMI trend chart shown in its own window."""

import tkinter as tk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


def show_trend(parent, name, records):
    """Open a window with a line chart of a user's BMI over time."""
    dates = [record[0][:16] for record in records]
    values = [record[3] for record in records]
    positions = range(len(records))

    window = tk.Toplevel(parent)
    window.title(f"BMI Trend - {name}")

    figure = Figure(figsize=(7, 4.5))
    axes = figure.add_subplot()
    axes.plot(positions, values, marker="o")
    axes.set_title(f"BMI trend for {name}")
    axes.set_xlabel("Date and time")
    axes.set_ylabel("BMI")
    axes.set_xticks(positions)
    axes.set_xticklabels(dates, rotation=45, ha="right")
    axes.grid(True)
    figure.tight_layout()

    canvas = FigureCanvasTkAgg(figure, master=window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)