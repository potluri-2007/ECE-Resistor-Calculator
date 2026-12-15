
import tkinter as tk
from tkinter import ttk, messagebox

# ==========================================
# ECE RESISTOR & OHM'S LAW CALCULATOR
# Developed using Python and Tkinter
# ==========================================

root = tk.Tk()
root.title("ECE Resistor & Ohm's Law Calculator")
root.geometry("750x650")
root.configure(bg="#eef2f7")
root.resizable(False, False)

# Colour settings
BG = "#eef2f7"
DARK = "#172554"
BLUE = "#2563eb"
WHITE = "#ffffff"
GREEN = "#15803d"


# ---------- Heading ----------

heading = tk.Label(
    root,
    text="ECE ENGINEERING CALCULATOR",
    font=("Arial", 22, "bold"),
    bg=DARK,
    fg=WHITE,
    pady=18
)
heading.pack(fill="x")

subtitle = tk.Label(
    root,
    text="Resistor Calculator | Ohm's Law | Circuit Analysis",
    font=("Arial", 11),
    bg=BG,
    fg="#475569"
)
subtitle.pack(pady=10)


# ---------- Notebook / Tabs ----------

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)

ohm_tab = tk.Frame(notebook, bg=WHITE)
series_tab = tk.Frame(notebook, bg=WHITE)
color_tab = tk.Frame(notebook, bg=WHITE)

notebook.add(ohm_tab, text="Ohm's Law")
notebook.add(series_tab, text="Series / Parallel")
notebook.add(color_tab, text="Resistor Colour Code")


# ---------- Helper Functions ----------

def create_label(parent, text, row, column=0):
    tk.Label(
        parent,
        text=text,
        font=("Arial", 11),
        bg=WHITE,
        fg=DARK
    ).grid(row=row, column=column, padx=15, pady=12, sticky="w")


def create_entry(parent, row, column=1):
    entry = tk.Entry(
        parent,
        font=("Arial", 12),
        width=22,
        relief="solid",
        bd=1
    )
    entry.grid(row=row, column=column, padx=15, pady=12)
    return entry


# ==========================================
# TAB 1: OHM'S LAW CALCULATOR
# ==========================================

tk.Label(
    ohm_tab,
    text="OHM'S LAW CALCULATOR",
    font=("Arial", 17, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(pady=15)

ohm_frame = tk.Frame(ohm_tab, bg=WHITE)
ohm_frame.pack(pady=10)

create_label(ohm_frame, "Voltage (V):", 0)
voltage_entry = create_entry(ohm_frame, 0)

create_label(ohm_frame, "Current (A):", 1)
current_entry = create_entry(ohm_frame, 1)

create_label(ohm_frame, "Resistance (Ohms):", 2)
resistance_entry = create_entry(ohm_frame, 2)

ohm_result = tk.Label(
    ohm_tab,
    text="Calculated result will appear here",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=GREEN
)
ohm_result.pack(pady=15)


def calculate_ohm():
    try:
        v_text = voltage_entry.get().strip()
        i_text = current_entry.get().strip()
        r_text = resistance_entry.get().strip()

        entered = [
            v_text != "",
            i_text != "",
            r_text != ""
        ]

        if sum(entered) != 2:
            messagebox.showwarning(
                "Input Error",
                "Enter exactly two values to calculate the third."
            )
            return

        v = float(v_text) if v_text else None
        i = float(i_text) if i_text else None
        r = float(r_text) if r_text else None

        if any(x is not None and x < 0 for x in (v, i, r)):
            raise ValueError("Values cannot be negative.")

        if r == 0 or i == 0:
            raise ValueError("Resistance and current cannot be zero.")

        if v is None:
            v = i * r
            voltage_entry.delete(0, tk.END)
            voltage_entry.insert(0, str(round(v, 4)))
            answer = f"Voltage = {v:.4f} V"

        elif i is None:
            i = v / r
            current_entry.delete(0, tk.END)
            current_entry.insert(0, str(round(i, 4)))
            answer = f"Current = {i:.4f} A"

        else:
            r = v / i
            resistance_entry.delete(0, tk.END)
            resistance_entry.insert(0, str(round(r, 4)))
            answer = f"Resistance = {r:.4f} Ohms"

        ohm_result.config(text=answer)

    except ValueError as error:
        messagebox.showerror("Calculation Error", str(error))


tk.Button(
    ohm_tab,
    text="CALCULATE",
    font=("Arial", 11, "bold"),
    bg=BLUE,
    fg=WHITE,
    width=20,
    command=calculate_ohm
).pack(pady=8)


# ==========================================
# TAB 2: SERIES AND PARALLEL RESISTANCE
# ==========================================

tk.Label(
    series_tab,
    text="SERIES AND PARALLEL RESISTANCE",
    font=("Arial", 16, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(pady=20)

series_frame = tk.Frame(series_tab, bg=WHITE)
series_frame.pack(pady=10)

create_label(series_frame, "Resistor R1 (Ohms):", 0)
r1_entry = create_entry(series_frame, 0)

create_label(series_frame, "Resistor R2 (Ohms):", 1)
r2_entry = create_entry(series_frame, 1)

series_result = tk.Label(
    series_tab,
    text="Result will appear here",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=GREEN
)
series_result.pack(pady=20)


def calculate_series():
    try:
        r1 = float(r1_entry.get())
        r2 = float(r2_entry.get())

        if r1 <= 0 or r2 <= 0:
            raise ValueError("Enter positive resistance values.")

        total = r1 + r2
        series_result.config(
            text=f"Total Series Resistance = {total:.4f} Ohms"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


def calculate_parallel():
    try:
        r1 = float(r1_entry.get())
        r2 = float(r2_entry.get())

        if r1 <= 0 or r2 <= 0:
            raise ValueError("Enter positive resistance values.")

        total = (r1 * r2) / (r1 + r2)
        series_result.config(
            text=f"Total Parallel Resistance = {total:.4f} Ohms"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


tk.Button(
    series_tab,
    text="SERIES CALCULATION",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=23,
    command=calculate_series
).pack(pady=6)

tk.Button(
    series_tab,
    text="PARALLEL CALCULATION",
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=23,
    command=calculate_parallel
).pack(pady=6)


# ==========================================
# TAB 3: FOUR BAND RESISTOR COLOUR CODE
# ==========================================

tk.Label(
    color_tab,
    text="FOUR BAND RESISTOR CALCULATOR",
    font=("Arial", 16, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(pady=15)

color_frame = tk.Frame(color_tab, bg=WHITE)
color_frame.pack(pady=10)

digits = {
    "Black": 0,
    "Brown": 1,
    "Red": 2,
    "Orange": 3,
    "Yellow": 4,
    "Green": 5,
    "Blue": 6,
    "Violet": 7,
    "Grey": 8,
    "White": 9
}

multipliers = {
    **{name: 10 ** value for name, value in digits.items()},
    "Gold": 0.1,
    "Silver": 0.01
}

tolerances = {
    "Brown": 1,
    "Red": 2,
    "Green": 0.5,
    "Blue": 0.25,
    "Violet": 0.1,
    "Grey": 0.05,
    "Gold": 5,
    "Silver": 10
}


def create_dropdown(parent, values, row):
    dropdown = ttk.Combobox(
        parent,
        values=values,
        state="readonly",
        width=18,
        font=("Arial", 10)
    )
    dropdown.grid(row=row, column=1, padx=15, pady=9)
    dropdown.current(0)
    return dropdown


create_label(color_frame, "First Band:", 0)
band1 = create_dropdown(color_frame, list(digits.keys()), 0)

create_label(color_frame, "Second Band:", 1)
band2 = create_dropdown(color_frame, list(digits.keys()), 1)

create_label(color_frame, "Multiplier:", 2)
band3 = create_dropdown(color_frame, list(multipliers.keys()), 2)

create_label(color_frame, "Tolerance:", 3)
band4 = create_dropdown(color_frame, list(tolerances.keys()), 3)

color_result = tk.Label(
    color_tab,
    text="Select colours and calculate",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=GREEN
)
color_result.pack(pady=15)


def calculate_color_code():
    first = band1.get()
    second = band2.get()
    multiplier = band3.get()
    tolerance = band4.get()

    if first == "Black":
        messagebox.showerror(
            "Invalid Band",
            "Black cannot be used as the first significant digit."
        )
        return

    value = (
        digits[first] * 10 + digits[second]
    ) * multipliers[multiplier]

    tol = tolerances[tolerance]

    minimum = value * (1 - tol / 100)
    maximum = value * (1 + tol / 100)

    color_result.config(
        text=(
            f"Resistance: {value:g} Ohms\n"
            f"Tolerance: ±{tol:g}%\n"
            f"Minimum: {minimum:g} Ohms\n"
            f"Maximum: {maximum:g} Ohms"
        )
    )


tk.Button(
    color_tab,
    text="CALCULATE RESISTANCE",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 11, "bold"),
    width=25,
    command=calculate_color_code
).pack(pady=10)


# ---------- Footer ----------

footer = tk.Label(
    root,
    text="ECE Mini Project | Developed using Python & Tkinter",
    font=("Arial", 9),
    bg=DARK,
    fg=WHITE,
    pady=10
)
footer.pack(fill="x", side="bottom")


# ---------- Run Application ----------

root.mainloop()
