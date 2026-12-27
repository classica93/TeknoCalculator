#!/usr/bin/env python3
"""TeknoCalculator - Main application entry point."""

import sys
from tkinter import *
from calculator import CalculatorLogic


class TeknoCalculator:
    """Main calculator application with modern dark theme UI."""

    def __init__(self, root):
        self.root = root
        self.logic = CalculatorLogic()
        self.current_display = "0"
        
        self._setup_styles()
        self._setup_ui()
        self._setup_bindings()
        
        # Center window and set geometry
        self.root.title("TeknoCalculator")
        self.root.minsize(300, 400)
        self.center_window()

    def _setup_styles(self):
        """Configure the dark theme."""
        bg_color = "#1e1e1e"
        fg_color = "#ffffff"
        btn_bg = "#2d2d2d"
        btn_hover = "#3d3d3d"
        
        self.root.configure(bg=bg_color)

    def _setup_ui(self):
        """Set up the calculator UI layout."""
        main_frame = Frame(self.root, bg="#1e1e1e")
        main_frame.pack(fill=BOTH, expand=YES)
        
        # Display screen
        self.display_frame = Frame(main_frame, bg="#1a1a1a")
        self.display_frame.pack(fill=X, padx=5, pady=(5, 2))
        
        self.display_label = Label(self.display_frame, text="0", font=("Segoe UI", 36),
                                   bg="#1a1a1a", fg="#ffffff", anchor=E)
        self.display_label.pack(fill=X, pady=(0, 5))
        
        # Button grid frame - uses grid() for calculator buttons
        button_grid_frame = Frame(main_frame, bg="#2d2d2d")
        button_grid_frame.pack(fill=BOTH, expand=YES)
        
        button_layout = [
            ("C", 0, 0), (",", 0, 1), ("%", 0, 2), ("/", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("×", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("+", 3, 3),
            ("←", 4, 0), ("0", 4, 1), (".", 4, 2), ("=", 4, 3),
            ("√", 5, 0), ("π", 5, 1), ("(", 5, 2), (")", 5, 3),
        ]
        
        for text, row, col in button_layout:
            btn = Button(button_grid_frame, text=text, width=4, height=2, font=("Segoe UI", 16),
                        bg="#2d2d2d", fg="#ffffff", border="0", relief=RAISED, cursor="hand2",
                        activebackground="#3d3d3d", command=lambda t=text: self._on_button(t))
            btn.grid(row=row, column=col, padx=3, pady=3, sticky=NSEW)
        
        # Clear button in display area
        clear_btn = Button(self.display_frame, text="CLEAR", font=("Segoe UI", 20),
                          bg="#e74c3c", fg="white", border=0, activebackground="#c0392b",
                          cursor="hand2", command=self.clear_display)
        clear_btn.pack(fill=X, side=BOTTOM, pady=(0, 5))

    def _setup_bindings(self):
        """Set up keyboard bindings."""
        self.root.bind("<KeyPress>", self._on_key_press)
        self.root.bind("<Return>", lambda e: self._on_button("="))
        self.root.bind("<Escape>", lambda e: self.clear_display())

    def _on_button(self, text):
        """Handle button click."""
        ops = {
            "÷": "/", "×": "*", 
            "+": "+", "-": "-",
            "=": "=",
            ",": ".",
            "%": "%",
            "π": "π",
            "e": "e",
        }
        
        if text == "=":
            result = self.logic.compute_result()
            if result == 0:
                # Error occurred
                self.current_display = "Error"
            else:
                self.current_display = str(result)
            self.update_display()
        elif text in ops:
            display_text = ops.get(text, text)
            self.logic.input_operator(display_text)
            self.update_display()
        elif text == ",":
            self.logic.input_decimal()
            self.update_display()
        elif text in ["←", "/", "+", "-", "*", "="]:
            # Visual indicators for operators
            pass  # Handled by logic
        elif text in ["/", "×", "+", "-"]:
            # These will be displayed as symbols
            op_map = {"/": "/", "*": "×"}
            self.logic.input_operator(op_map.get(text, text))
            self.update_display()
        elif text == ".":
            self.logic.input_decimal()
            self.update_display()
        elif text == "←":
            # Backspace - remove last character
            current = self.current_display
            if len(current) > 1:
                self.current_display = current[:-1]
                self.update_display()
        elif text in ["π", "e"]:
            self.logic.set_display(text)
            self.update_display()
        elif text == "√":
            # Square root of current value or display
            if self.display_label and self.display_label.cget("text"):
                try:
                    val = float(self.display_label.cget("text"))
                    if val >= 0:
                        self.logic.set_display(f"{val**0.5}")
                        self.update_display()
                    else:
                        self.current_display = "Error"
                        self.update_display()
                except:
                    pass
        elif text == "(" or text == ")":
            self.logic.input_left_paren() if text == "(" else self.logic.input_right_paren()
            self.update_display()

    def _on_key_press(self, event):
        """Handle keyboard input."""
        key = event.char
        
        if key in ["/", "+", "-", "*", "="]:
            self._on_button(key)
        elif key == ",":
            self.logic.input_decimal()
            self.update_display()
        elif key.isdigit():
            self.logic.input_digit(key)
            self.update_display()
        elif key == "\b":  # Backspace
            self.current_display = self.current_display[:-1] if len(self.current_display) > 1 else "0"
            self.update_display()
        elif key.lower() == "escape":
            self.clear_display()

    def clear_display(self):
        """Clear the display."""
        self.current_display = "0"
        self.logic.clear()
        self.update_display()

    def update_display(self):
        """Update display label."""
        text = self.current_display.replace("/", "÷").replace("*", "×")
        self.display_label.config(text=text)

    def compute_result(self):
        """Compute and display the result."""
        try:
            result = self.logic.compute_result()
            if result == 0 or result != result:  # Error or NaN
                self.current_display = "Error"
            else:
                self.current_display = str(result)
            self.update_display()
        except Exception as e:
            self.current_display = "Error"
            self.update_display()

    def center_window(self):
        """Center window on screen."""
        self.root.update_idletasks()
        width = 350
        height = 480
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"+{x}+{y}")


def main():
    """Main entry point."""
    root = Tk()
    app = TeknoCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
