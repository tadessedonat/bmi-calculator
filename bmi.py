import tkinter as tk
from tkinter import messagebox


def calculate_bmi(weight, height):
    """Calculate BMI using weight in kilograms and height in metres."""
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    return weight / (height ** 2)


def get_bmi_category(bmi):
    """Return a category based on the calculated BMI."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obesity"


class BMIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator")
        self.root.geometry("420x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        title = tk.Label(
            root,
            text="BMI CALCULATOR",
            font=("Arial", 22, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        )
        title.pack(pady=(25, 5))

        subtitle = tk.Label(
            root,
            text="Calculate your Body Mass Index",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        )
        subtitle.pack(pady=(0, 25))

        tk.Label(
            root,
            text="Weight (kg)",
            font=("Arial", 12, "bold"),
            bg="#f1f5f9"
        ).pack()

        self.weight_entry = tk.Entry(
            root,
            font=("Arial", 14),
            justify="center",
            width=22
        )
        self.weight_entry.pack(pady=8)

        tk.Label(
            root,
            text="Height (metres)",
            font=("Arial", 12, "bold"),
            bg="#f1f5f9"
        ).pack(pady=(12, 0))

        self.height_entry = tk.Entry(
            root,
            font=("Arial", 14),
            justify="center",
            width=22
        )
        self.height_entry.pack(pady=8)

        calculate_button = tk.Button(
            root,
            text="Calculate BMI",
            command=self.calculate,
            font=("Arial", 12, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            width=20,
            cursor="hand2",
            relief="flat"
        )
        calculate_button.pack(pady=22)

        self.result_label = tk.Label(
            root,
            text="Your result will appear here",
            font=("Arial", 12),
            bg="#f1f5f9",
            fg="#334155",
            justify="center"
        )
        self.result_label.pack(pady=10)

        footer = tk.Label(
            root,
            text="Educational tool — not a medical diagnosis",
            font=("Arial", 9),
            bg="#f1f5f9",
            fg="#94a3b8"
        )
        footer.pack(side="bottom", pady=15)

    def calculate(self):
        weight_text = self.weight_entry.get().strip()
        height_text = self.height_entry.get().strip()

        # Check for empty fields
        if not weight_text or not height_text:
            messagebox.showerror(
                "Missing input",
                "Please fill in both weight and height."
            )
            return

        # Check that inputs are numbers
        try:
            weight = float(weight_text)
            height = float(height_text)

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter numbers only for weight and height."
            )
            return

        # Check that values are positive
        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Invalid values",
                "Weight and height must be greater than zero."
            )
            return

        # Calculate BMI
        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)

        self.result_label.config(
            text=f"Your BMI: {bmi:.2f}\nCategory: {category}",
            fg="#15803d"
        )


if __name__ == "__main__":
    window = tk.Tk()
    app = BMIApp(window)
    window.mainloop()