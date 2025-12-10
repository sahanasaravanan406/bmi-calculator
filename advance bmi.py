import tkinter as tk
from tkinter import messagebox
import csv
import os

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError("Weight and height must be positive numbers.")

        bmi = weight / (height * height)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi <= 24.9:   
            category = "Normal weight"
        elif 25 <= bmi <= 29.9:     
            category = "Overweight"
        else:
            category = "Obesity"

        result_label.config(text=f"BMI: {bmi:.2f} ({category})")

        save_data(weight, height, bmi, category)

    except ValueError as e:
        messagebox.showerror("Error", f"Invalid input! {e}")

def save_data(weight, height, bmi, category):
    file_exists = os.path.isfile("bmi_records.csv")

    with open("bmi_records.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Weight(kg)", "Height(m)", "BMI", "Category"])

        writer.writerow([weight, height, f"{bmi:.2f}", category])

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x300")

tk.Label(root, text="Enter Weight (kg):").pack()
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Enter Height (m):").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack()

root.mainloop()
