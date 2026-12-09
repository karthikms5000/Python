import tkinter as tk
from tkinter import font, messagebox
from datetime import datetime, timedelta

class AlarmCountdownTimer:
    def __init__(self, master):
        self.master = master
        master.title("24h Alarm Timer")
        master.geometry("600x400")
        master.configure(bg="black")

        self.time_left = 0
        self.is_running = False
        self.after_id = None

        # Custom font for the timer display
        self.timer_font = font.Font(family="Helvetica", size=80, weight="bold")

        # Label to display the timer
        self.timer_label = tk.Label(
            master,
            text="00:00:00",
            font=self.timer_font,
            fg="cyan",
            bg="black"
        )
        self.timer_label.pack(expand=True, pady=(20, 10))

        # Frame for input and buttons
        input_frame = tk.Frame(master, bg="black")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Set alarm time (HH:MM):", bg="black", fg="white", font=("Helvetica", 14)).pack(side=tk.LEFT)
        self.time_entry = tk.Entry(input_frame, width=6, font=("Helvetica", 16))
        self.time_entry.pack(side=tk.LEFT, padx=10)
        self.time_entry.insert(0, "12:00")

        # Frame for buttons
        button_frame = tk.Frame(master, bg="black")
        button_frame.pack(pady=10)

        self.start_button = tk.Button(
            button_frame,
            text="Start",
            font=("Helvetica", 16),
            command=self.start_timer
        )
        self.start_button.pack(side=tk.LEFT, padx=10)

        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            font=("Helvetica", 16),
            command=self.reset_timer,
            state=tk.DISABLED
        )
        self.reset_button.pack(side=tk.LEFT, padx=10)

    def start_timer(self):
        if self.is_running:
            return

        try:
            time_str = self.time_entry.get()
            alarm_time = datetime.strptime(time_str, "%H:%M")
            
            now = datetime.now()
            target_time = now.replace(
                hour=alarm_time.hour,
                minute=alarm_time.minute,
                second=0,
                microsecond=0
            )

            # If the target time is in the past, set it for the next day
            if target_time <= now:
                target_time += timedelta(days=1)
            
            time_difference = target_time - now
            self.time_left = int(time_difference.total_seconds())

            self.is_running = True
            self.start_button.config(state=tk.DISABLED)
            self.reset_button.config(state=tk.NORMAL)
            self.update_timer()

        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid time in HH:MM format.")
            self.time_entry.delete(0, tk.END)
            self.time_entry.insert(0, "12:00")

    def reset_timer(self):
        if self.after_id:
            self.master.after_cancel(self.after_id)
        
        self.is_running = False
        self.time_left = 0
        self.start_button.config(state=tk.NORMAL)
        self.reset_button.config(state=tk.DISABLED)
        self.timer_label.config(text="00:00:00", fg="cyan")

    def update_timer(self):
        if self.is_running and self.time_left > 0:
            minutes, seconds = divmod(self.time_left, 60)
            hours, minutes = divmod(minutes, 60)
            time_string = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            
            self.timer_label.config(text=time_string)
            self.time_left -= 1
            self.after_id = self.master.after(1000, self.update_timer)
        elif self.time_left == 0 and self.is_running:
            self.timer_label.config(text="Time's up!", fg="red")
            self.is_running = False
            self.start_button.config(state=tk.NORMAL)
            self.reset_button.config(state=tk.DISABLED)
            
            # Optional: Add a sound or message
            messagebox.showinfo("Alarm", "The alarm is complete!")
            self.after_id = None

# Create the main window and run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmCountdownTimer(root)
    root.mainloop()
