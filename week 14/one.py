import tkinter as tk
from tkinter import ttk

class ProgressBarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Parallel Task Dashboard")
        self.root.geometry("400x200")

        self.running = False

        # --- Create Widgets ---

        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill="both", expand=True)

        # Task 1
        ttk.Label(main_frame, text="Task 1 (Fast):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.pb1 = ttk.Progressbar(main_frame, orient="horizontal", length=250, mode="determinate")
        self.pb1.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        # Task 2
        ttk.Label(main_frame, text="Task 2 (Medium):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.pb2 = ttk.Progressbar(main_frame, orient="horizontal", length=250, mode="determinate")
        self.pb2.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        # Task 3
        ttk.Label(main_frame, text="Task 3 (Slow):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.pb3 = ttk.Progressbar(main_frame, orient="horizontal", length=250, mode="determinate")
        self.pb3.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)

        self.start_button = ttk.Button(button_frame, text="Start Tasks", command=self.start_tasks)
        self.start_button.pack(side="left", padx=5)

        self.stop_button = ttk.Button(button_frame, text="Stop Tasks", command=self.stop_tasks, state="disabled")
        self.stop_button.pack(side="left", padx=5)
        
        # Configure grid resizing
        main_frame.columnconfigure(1, weight=1)

    def start_tasks(self):
        """Starts or restarts the progress simulation."""
        if self.running:
            return

        self.running = True
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")

        # Reset progress bars
        self.pb1['value'] = 0
        self.pb2['value'] = 0
        self.pb3['value'] = 0

        # Start the update loop
        self.update_progress()

    def stop_tasks(self):
        """Stops the progress simulation."""
        self.running = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")

    def update_progress(self):
        """The main update loop, run via root.after()."""
        if not self.running:
            return

        all_done = True

        # Update each bar at a different speed
        if self.pb1['value'] < 100:
            self.pb1['value'] += 2.0  # Fast
            all_done = False
        
        if self.pb2['value'] < 100:
            self.pb2['value'] += 0.8  # Medium
            all_done = False

        if self.pb3['value'] < 100:
            self.pb3['value'] += 0.5  # Slow
            all_done = False

        if all_done:
            self.stop_tasks()
        else:
            # Schedule the next update in 50ms
            self.root.after(50, self.update_progress)

if __name__ == "__main__":
    app_root = tk.Tk()
    app = ProgressBarApp(app_root)
    app_root.mainloop()