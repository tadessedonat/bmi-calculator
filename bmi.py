import csv
import tkinter as tk
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from tkinter import messagebox

# ---------------- CUSTOM EXCEPTIONS ----------------

class BmiError(Exception):
    """Base exception for BMI-related errors."""


class InvalidNumberError(BmiError):
    """Raised when an input is not a valid number."""


class NonPositiveError(BmiError):
    """Raised when a measurement is zero or negative."""


class MeasurementRangeError(BmiError):
    """Raised when a measurement is outside a reasonable range."""


# ---------------- INPUT VALIDATION ----------------

def parse_number(value: str, field_name: str) -> float:
    """Convert input into a valid positive number."""
    try:
        number = float(value)
    except ValueError:
        raise InvalidNumberError(
            f"{field_name} must be a valid number."
        ) from None

    if number <= 0:
        raise NonPositiveError(
            f"{field_name} must be greater than zero."
        )

    return number


# ---------------- BMI CALCULATION ----------------

def calculate_bmi(weight: float, height: float) -> float:
    """Calculate BMI using weight in kilograms and height in meters."""
    if weight <= 0 or height <= 0:
        raise NonPositiveError("Weight and height must be positive.")

    return weight / (height ** 2)


def get_bmi_category(bmi: float) -> str:
    """Return the BMI category."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    return "Obese"


# ---------------- MEASUREMENT CLASS ----------------

class Measurement:
    """Store and validate a person's measurements."""

    def __init__(self, weight: float, height: float) -> None:
        self.weight = weight
        self.height = height

    @property
    def weight(self) -> float:
        return self._weight

    @weight.setter
    def weight(self, value: float) -> None:
        if not 2 <= value <= 500:
            raise MeasurementRangeError(
                "Weight must be between 2 and 500 kg."
            )
        self._weight = value

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if not 0.5 <= value <= 2.5:
            raise MeasurementRangeError(
                "Height must be between 50 and 250 cm."
            )
        self._height = value

    @property
    def bmi(self) -> float:
        return calculate_bmi(self.weight, self.height)

    @property
    def category(self) -> str:
        return get_bmi_category(self.bmi)

    def __repr__(self) -> str:
        return (
            f"Measurement(weight={self.weight}, "
            f"height={self.height}, bmi={self.bmi:.2f})"
        )


# ---------------- HISTORY ----------------

@dataclass
class Record:
    date: str
    bmi: float
    category: str


class History:
    """Store and manage BMI calculation records."""

    def __init__(self) -> None:
        self.records: list[Record] = []

    def add(self, record: Record) -> None:
        self.records.append(record)

    def __len__(self) -> int:
        return len(self.records)

    def __iter__(self) -> Iterator[Record]:
        return iter(self.records)

    def __getitem__(self, index: int) -> Record:
        return self.records[index]

    def save_csv(self, filename: str = "bmi_history.csv") -> None:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "BMI", "Category"])

            for record in self.records:
                writer.writerow([
                    record.date,
                    f"{record.bmi:.2f}",
                    record.category
                ])


# ---------------- TKINTER APPLICATION ----------------

class App(tk.Tk):
    """Graphical BMI calculator application."""
    
    def __init__(self) -> None:
        super().__init__()

        self.title("BMI Calculator")
        self.geometry("420x480")
        self.resizable(False, False)
        self.configure(bg="#f0f4f8")

        self.history = History()

        self.create_widgets()

    def create_widgets(self) -> None:
        title = tk.Label(
            self,
            text="BMI CALCULATOR",
            font=("Arial", 22, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )
        title.pack(pady=25)

        tk.Label(
            self,
            text="Weight (kg)",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        self.weight_entry = tk.Entry(
            self,
            font=("Arial", 13),
            justify="center"
        )
        self.weight_entry.pack(pady=8)

        tk.Label(
            self,
            text="Height (cm)",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        self.height_entry = tk.Entry(
            self,
            font=("Arial", 13),
            justify="center"
        )
        self.height_entry.pack(pady=8)

        calculate_button = tk.Button(
            self,
            text="Calculate BMI",
            command=self.calculate,
            font=("Arial", 12, "bold"),
            bg="#2563eb",
            fg="white",
            padx=20,
            pady=8
        )
        calculate_button.pack(pady=20)

        self.result_label = tk.Label(
            self,
            text="Enter your measurements",
            font=("Arial", 14, "bold"),
            bg="#f0f4f8",
            fg="#1e3a5f"
        )
        self.result_label.pack(pady=10)

        self.history_button = tk.Button(
            self,
            text="Save History to CSV",
            command=self.save_history,
            font=("Arial", 10),
            bg="#16a34a",
            fg="white"
        )
        self.history_button.pack(pady=15)

    def calculate(self) -> None:
        try:
            weight = parse_number(
                self.weight_entry.get(), "Weight"
            )

            height_cm = parse_number(
                self.height_entry.get(), "Height"
            )

            height_m = height_cm / 100

            measurement = Measurement(weight, height_m)

            record = Record(
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                bmi=measurement.bmi,
                category=measurement.category
            )

            self.history.add(record)

            self.result_label.config(
                text=(
                    f"BMI: {measurement.bmi:.2f}\n"
                    f"Category: {measurement.category}"
                )
            )

        except BmiError as error:
            messagebox.showerror("Input Error", str(error))

    def save_history(self) -> None:
        if len(self.history) == 0:
            messagebox.showwarning(
                "No History",
                "Please calculate BMI before saving history."
            )
            return

        try:
            self.history.save_csv()
            messagebox.showinfo(
                "Success",
                "BMI history saved as bmi_history.csv"
            )
        except OSError as error:
            messagebox.showerror(
                "File Error",
                f"Could not save history: {error}"
            )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app = App()
    app.mainloop()