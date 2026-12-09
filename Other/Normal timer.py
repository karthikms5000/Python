import tkinter as tk
from tkinter import font
import time

class CountdownTimer:
    def __init__(self, master):
        self.master = master
        master.title("Alarm Timer")
        master.geometry("600x400")
        master.configure(bg="black")

        # Global variables
        self.time_left = 0
        self.is_running = False

        # Custom font for the timer display
        self.timer_font = font.Font(family="Helvetica", size=100, weight="bold")

        # Label to display the timer
        self.timer_label = tk.Label(
            master,
            text="00:00:00",
            font=self.timer_font,
            fg="cyan",
            bg="black"
        )
        self.timer_label.pack(expand=True)

        # Frame for buttons
        button_frame = tk.Frame(master, bg="black")
        button_frame.pack(pady=10)

        # Start button
        self.start_button = tk.Button(
            button_frame,
            text="Start",
            font=("Helvetica", 16),
            command=self.start_timer
        )
        self.start_button.pack(side=tk.LEFT, padx=10)

        # Reset button
        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            font=("Helvetica", 16),
            command=self.reset_timer,
            state=tk.DISABLED
        )
        self.reset_button.pack(side=tk.LEFT, padx=10)

        # Optional: Add an entry field for user-set time
        self.entry_frame = tk.Frame(master, bg="black")
        self.entry_frame.pack(pady=10)

        tk.Label(self.entry_frame, text="Set time (minutes):", bg="black", fg="white").pack(side=tk.LEFT)
        self.minutes_entry = tk.Entry(self.entry_frame, width=5)
        self.minutes_entry.pack(side=tk.LEFT)
        self.minutes_entry.insert(0, "1")  # Default to 1 minute

    def start_timer(self):
        try:
            minutes = int(self.minutes_entry.get())
            self.time_left = minutes * 60
            self.is_running = True
            self.start_button.config(state=tk.DISABLED)
            self.reset_button.config(state=tk.NORMAL)
            self.update_timer()
        except ValueError:
            self.timer_label.config(text="Invalid input!")

    def reset_timer(self):
        self.is_running = False
        self.time_left = 0
        self.start_button.config(state=tk.NORMAL)
        self.reset_button.config(state=tk.DISABLED)
        self.timer_label.config(text="00:00:00")

    def update_timer(self):
        if self.is_running and self.time_left > 0:
            # Format time as HH:MM:SS
            minutes, seconds = divmod(self.time_left, 60)
            hours, minutes = divmod(minutes, 60)
            time_string = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            
            self.timer_label.config(text=time_string)
            self.time_left -= 1
            self.master.after(1000, self.update_timer)
        elif self.time_left == 0 and self.is_running:
            self.timer_label.config(text="Time's up!", fg="red")
            self.is_running = False
            self.start_button.config(state=tk.NORMAL)
            self.reset_button.config(state=tk.DISABLED)

# Create the main window and run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CountdownTimer(root)
    root.mainloop()

