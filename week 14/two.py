import tkinter as tk
from tkinter import ttk
from tkinter import font

class ThemedApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Themed Application")
        self.root.geometry("350x450")

        # 1. Create the Style object
        self.style = ttk.Style(self.root)

        # 2. Set an initial theme (e.g., 'clam', 'alt', 'default', 'vista')
        # 'clam' is often a good base for customizing.
        try:
            self.style.theme_use('clam')
        except tk.TclError:
            print("Could not find 'clam' theme, using default.")
            self.style.theme_use('default')

        # 3. Define custom styles
        # Configure the main window background
        self.root.configure(bg="#2E2E2E")

        # Configure a custom 'Header.TLabel' style
        self.style.configure(
            'Header.TLabel',
            background="#2E2E2E",
            foreground="#00AEEF",
            font=('Helvetica', 18, 'bold')
        )

        # Configure a custom 'TFrame' style
        self.style.configure(
            'TFrame',
            background="#2E2E2E"
        )
        
        # Configure a standard 'TLabel' style
        self.style.configure(
            'TLabel',
            background="#2E2E2E",
            foreground="white",
            font=('Arial', 11)
        )

        # Configure 'TButton' style
        self.style.configure(
            'TButton',
            font=('Arial', 12, 'bold'),
            background='#00AEEF',
            foreground='white'
        )
        # Use .map() to change style based on state (e.g., 'active' for hover/press)
        self.style.map(
            'TButton',
            background=[('active', '#007ACC'), ('disabled', '#555555')]
        )
        
        # Configure 'TCheckbutton' and 'TRadiobutton'
        self.style.configure(
            'TCheckbutton',
            background="#2E2E2E",
            foreground="white",
            font=('Arial', 11)
        )
        self.style.map(
            'TCheckbutton',
            background=[('active', '#444444')]
        )
        self.style.configure(
            'TRadiobutton',
            background="#2E2E2E",
            foreground="white",
            font=('Arial', 11)
        )
        self.style.map(
            'TRadiobutton',
            background=[('active', '#444444')]
        )

        # --- Create Widgets ---
        
        # Use a ttk.Frame with the 'TFrame' style
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill="both", expand=True)

        # Use the custom 'Header.TLabel' style
        header_label = ttk.Label(main_frame, text="Custom Themed App", style="Header.TLabel")
        header_label.pack(pady=10)

        # Standard widgets will pick up the 'TWidget' styles
        ttk.Label(main_frame, text="This app uses custom ttk styles.").pack(pady=5)

        ttk.Entry(main_frame, width=30).pack(pady=10, ipady=4)
        
        ttk.Button(main_frame, text="Styled Button").pack(pady=10, fill='x', ipady=5)
        
        ttk.Checkbutton(main_frame, text="A custom checkbutton").pack(pady=5, anchor='w')

        radio_var = tk.StringVar()
        ttk.Radiobutton(main_frame, text="Option A", variable=radio_var, value="A").pack(pady=2, anchor='w')
        ttk.Radiobutton(main_frame, text="Option B", variable=radio_var, value="B").pack(pady=2, anchor='w')

        # Theme switcher
        ttk.Label(main_frame, text="Change Theme:").pack(pady=(15, 5))
        self.theme_var = tk.StringVar()
        theme_cb = ttk.Combobox(
            main_frame, 
            textvariable=self.theme_var, 
            values=self.style.theme_names()
        )
        theme_cb.set(self.style.theme_use())
        theme_cb.pack()
        theme_cb.bind("<<ComboboxSelected>>", self.change_theme)

    def change_theme(self, event):
        """Callback to change the application's theme."""
        selected_theme = self.theme_var.get()
        print(f"Changing theme to: {selected_theme}")
        try:
            self.style.theme_use(selected_theme)
            # Re-apply our custom styles after changing the theme,
            # as changing themes can reset them.
            self.apply_custom_styles() 
        except tk.TclError:
            print(f"Could not apply theme: {selected_theme}")

    def apply_custom_styles(self):
        """Helper to re-apply styles (needed after theme change)."""
        # This is a simplified re-application.
        # In a real app, you'd re-run the style.configure/map calls.
        # For this example, changing the theme will lose some custom
        # styles, demonstrating how themes interact.
        print("Note: Custom styles may need to be fully redefined after theme switch.")
        self.style.configure('Header.TLabel', font=('Helvetica', 18, 'bold'))
        # ... etc. ...


if __name__ == "__main__":
    app_root = tk.Tk()
    app = ThemedApp(app_root)
    app_root.mainloop()