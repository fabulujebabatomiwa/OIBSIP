# BMI Calculator

A Python BMI calculator with a graphical interface, saved records and trend charts.
Built for the Oasis Infobyte internship (Python Programming, Task 2, Advanced).

## Features

- Calculates BMI to 2 decimal places and shows its category
- Colour-coded results
- Rejects empty, non-numeric, negative and out-of-range input
- Saves records for multiple named users in SQLite
- Shows a line chart of a user's BMI over time
- Shows an error message if the database cannot be read or written

## Tech stack

Python, tkinter, SQLite, matplotlib

## How to run

```
python -m pip install matplotlib
python bmi_app.py
```

Command-line version:

```
python bmi_logic.py
```

## Files

| File | Purpose |
|---|---|
| `bmi_app.py` | Main window |
| `bmi_logic.py` | Calculation, classification and validation |
| `bmi_db.py` | Database storage |
| `bmi_chart.py` | Trend chart |

## BMI categories

| BMI | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 to below 25 | Normal |
| 25 to below 30 | Overweight |
| 30 and above | Obese |


## Screenshots

### Main window

![Main window 1](screenshots/main-window-1.png)
![Main window 2](screenshots/main-window-2.png)
![Main window 3](screenshots/main-window-3.png)

### Trend chart

![Trend chart 1](screenshots/trend-chart-1.png)
![Trend chart 2](screenshots/trend-chart-2.png)
![Trend chart 3](screenshots/trend-chart-3.png)