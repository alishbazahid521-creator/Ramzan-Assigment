import tkinter as tk
from tkinter import ttk
from datetime import datetime
import time

class CountdownTimer:
    def __init__(self, master):
        self.master = master
        self.master.title("Ramzan CountDown Timer")
        self.frame = tk.Frame(self.master)
        self.frame.pack(padx=10, pady=10)

        # Set target date
        self.target_date = datetime(2025, 3, 11)  # Ramzan start date (example)

        # Create UI elements
        self.label = tk.Label(self.frame, text="Ramzan CountDown Timer", font=("Arial", 24))
        self.label.pack()

        self.time_label = tk.Label(self.frame, text="", font=("Arial", 48))
        self.time_label.pack()

        self.update_timer()

    def update_timer(self):
        current_date = datetime.now()
        time_diff = self.target_date - current_date

        if time_diff.total_seconds() > 0:
            days = time_diff.days
            hours, remainder = divmod(time_diff.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)

            time_str = f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
            self.time_label.config(text=time_str)
        else:
            self.time_label.config(text="Ramzan has started!")

        self.master.after(1000, self.update_timer)

if __name__ == "__main__":
    root = tk.Tk()
    app = CountdownTimer(root)
    root.mainloop()
