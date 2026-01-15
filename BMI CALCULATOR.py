# -- coding: utf-8 --
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib.pyplot as plt

# -------------------- BMI Logic Class --------------------
class SmartBMI:
    def __init__(self, name, age, gender, height_cm, weight_kg):   # ✅ fixed __init__
        self.name = name
        self.age = age
        self.gender = gender
        self.height_m = height_cm / 100
        self.weight_kg = weight_kg
        self.bmi = self.calculate_bmi()
        self.category = self.get_category()

    def calculate_bmi(self):
        return round(self.weight_kg / (self.height_m ** 2), 2)

    def get_category(self):
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"

    def ideal_weight_range(self):
        min_weight = 18.5 * (self.height_m ** 2)
        max_weight = 24.9 * (self.height_m ** 2)
        return round(min_weight, 1), round(max_weight, 1)

    def health_tip(self):
        tips = {
            "Underweight": "Include more proteins and carbs in your diet.",
            "Normal weight": "Great job! Maintain a balanced lifestyle.",
            "Overweight": "Consider light exercise and a balanced diet.",
            "Obese": "Consult a nutritionist and start regular workouts."
        }
        return tips[self.category]

    def to_dict(self):
        min_w, max_w = self.ideal_weight_range()
        return {
            "Name": self.name,
            "Age": self.age,
            "Gender": self.gender,
            "Height (cm)": self.height_m * 100,
            "Weight (kg)": self.weight_kg,
            "BMI": self.bmi,
            "Category": self.category,
            "Ideal Min Wt (kg)": min_w,
            "Ideal Max Wt (kg)": max_w,
            "Health Tip": self.health_tip()
        }

# -------------------- GUI App --------------------
class BMIGUIApp:
    def __init__(self, root):   # ✅ fixed __init__
        self.root = root
        self.root.title("Smart BMI Analyzer 2.0 - GUI Version")
        self.root.geometry("500x480")
        self.root.configure(bg="#f3f3f3")

        self.users = []

        # --- Title ---
        tk.Label(root, text="Smart BMI Analyzer 2.0",
                 font=("Arial", 18, "bold"), bg="#f3f3f3", fg="#2c3e50").pack(pady=10)

        # --- Input Frame ---
        frame = tk.Frame(root, bg="#f3f3f3")
        frame.pack(pady=10)

        labels = ["Name", "Age", "Gender (M/F)", "Height (cm)", "Weight (kg)"]
        self.entries = {}
        for i, text in enumerate(labels):
            tk.Label(frame, text=text, bg="#f3f3f3", fg="#34495e",
                     font=("Arial", 11)).grid(row=i, column=0, sticky="w", pady=5, padx=10)
            entry = tk.Entry(frame, width=25)
            entry.grid(row=i, column=1, pady=5)
            self.entries[text] = entry

        # --- Buttons ---
        btn_frame = tk.Frame(root, bg="#f3f3f3")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Calculate BMI", command=self.calculate_bmi,
                  width=15, bg="#3498db", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Show Chart", command=self.show_chart,
                  width=15, bg="#2ecc71", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Exit", command=root.quit,
                  width=15, bg="#e74c3c", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5)

        # --- Result Section ---
        self.result_label = tk.Label(root, text="", bg="#f3f3f3", fg="#2c3e50", font=("Arial", 11))
        self.result_label.pack(pady=10)

        self.tip_label = tk.Label(root, text="", bg="#f3f3f3", fg="#27ae60",
                                  wraplength=450, font=("Arial", 10, "italic"))
        self.tip_label.pack(pady=5)

    # --- Calculate BMI ---
    def calculate_bmi(self):
        try:
            name = self.entries["Name"].get()
            age = int(self.entries["Age"].get())
            gender = self.entries["Gender (M/F)"].get().capitalize()
            height = float(self.entries["Height (cm)"].get())
            weight = float(self.entries["Weight (kg)"].get())

            user = SmartBMI(name, age, gender, height, weight)
            self.users.append(user.to_dict())

            min_w, max_w = user.ideal_weight_range()
            result_text = (f"BMI: {user.bmi} ({user.category})\n"
                           f"Ideal Weight Range: {min_w} kg - {max_w} kg")
            self.result_label.config(text=result_text)
            self.tip_label.config(text=f"Health Tip: {user.health_tip()}")

            # Save to CSV
            df = pd.DataFrame(self.users)
            df.to_csv("bmi_gui_records.csv", index=False)

            messagebox.showinfo("BMI Result", "BMI calculated successfully!")
            print("\n--- Current BMI Records ---")
            print(df.to_string(index=False))

        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numbers for age, height, and weight.")

    # --- Show Chart ---
    def show_chart(self):
        if not self.users:
            messagebox.showwarning("No Data", "Please calculate at least one BMI first.")
            return

        df = pd.DataFrame(self.users)
        plt.figure(figsize=(8, 5))
        plt.bar(df["Name"], df["BMI"], color="skyblue", edgecolor="black")
        plt.axhline(18.5, color='green', linestyle='--', label="Lower Healthy Limit (18.5)")
        plt.axhline(24.9, color='orange', linestyle='--', label="Upper Healthy Limit (24.9)")
        plt.title("BMI Chart for All Users")
        plt.xlabel("User")
        plt.ylabel("BMI Value")
        plt.legend()
        plt.tight_layout()
        plt.show()

# -------------------- MAIN PROGRAM --------------------
if __name__ == "__main__":   # ✅ fixed __name__
    root = tk.Tk()
    app = BMIGUIApp(root)
    root.mainloop()
