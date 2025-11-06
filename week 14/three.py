import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        # Style for larger buttons
        style = ttk.Style()
        style.configure('TButton', font=('Arial', 14), padding=10)
        style.configure('Display.TEntry', font=('Arial', 24), padding=10)

        # --- Display ---
        self.display_var = tk.StringVar()
        display = ttk.Entry(
            self.root,
            textvariable=self.display_var,
            justify="right",
            style="Display.TEntry",
            state="readonly" # User can't type directly
        )
        display.pack(fill="x", padx=10, pady=10)

        # --- Button Frame ---
        button_frame = ttk.Frame(self.root, padding=10)
        button_frame.pack(fill="both", expand=True)

        # Define the button layout (text, row, col, columnspan)
        buttons = [
            ('7', 1, 0, 1), ('8', 1, 1, 1), ('9', 1, 2, 1), ('/', 1, 3, 1),
            ('4', 2, 0, 1), ('5', 2, 1, 1), ('6', 2, 2, 1), ('*', 2, 3, 1),
            ('1', 3, 0, 1), ('2', 3, 1, 1), ('3', 3, 2, 1), ('-', 3, 3, 1),
            ('0', 4, 0, 1), ('.', 4, 1, 1), ('C', 4, 2, 1), ('+', 4, 3, 1),
            ('=', 5, 0, 4)  # Spans 4 columns
        ]

        # Create and grid the buttons
        for (text, row, col, span) in buttons:
            # Use a lambda to pass the button's text to the handler
            action = lambda t=text: self.on_button_click(t)
            
            btn = ttk.Button(button_frame, text=text, command=action)
            btn.grid(row=row, column=col, columnspan=span, sticky="nsew", padx=2, pady=2)

        # Configure grid row/column weights so they expand to fill the frame
        for i in range(6): # 5 rows (0-5)
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4): # 4 columns (0-3)
            button_frame.grid_columnconfigure(i, weight=1)

    def on_button_click(self, char):
        """Handles all button presses."""
        if char == 'C':
            # Clear the display
            self.display_var.set("")
        elif char == '=':
            # Calculate the result
            self.calculate()
        else:
            # Append the character to the display
            current_text = self.display_var.get()
            self.display_var.set(current_text + str(char))

    def calculate(self):
        """
        Evaluates the expression in the display.
        Uses eval() which is simple but NOT safe for production code.
        """
        expression = self.display_var.get()
        try:
            # A simple filter for allowed characters to make eval() slightly safer
            allowed_chars = "0123456789.+-*/"
            if all(c in allowed_chars for c in expression):
                result = str(eval(expression))
                self.display_var.set(result)
            else:
                self.display_var.set("Invalid Input")
        except ZeroDivisionError:
            self.display_var.set("Error: Div by 0")
        except Exception as e:
            print(e) # For debugging
            self.display_var.set("Error")

if __name__ == "__main__":
    app_root = tk.Tk()
    app = Calculator(app_root)
    app_root.mainloop()