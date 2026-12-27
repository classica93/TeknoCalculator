#!/usr/bin/env python3
"""TeknoCalculator - Calculator logic module."""


class CalculatorLogic:
    """Handles all calculator logic and expression evaluation."""

    def __init__(self):
        self.display = ""  # Display string
        self.previous_value = None  # Previous result or operand
        self.last_operation = None  # Last operation pressed (+, -, *, /, etc.)
        self.clear_on_enter = False  # Flag to clear on next input

    def set_display(self, text):
        """Set display text."""
        self.display = text

    def get_display(self) -> str:
        """Get current display string."""
        return self.display

    def clear(self) -> str:
        """Clear the calculator state."""
        self.display = ""
        self.previous_value = None
        self.last_operation = None
        self.clear_on_enter = False
        return ""

    def backspace(self) -> str:
        """Remove last character from display."""
        if not self.display:
            return ""
        return self.display[:-1]

    def input_digit(self, digit: str):
        """Input a digit."""
        if self.clear_on_enter and self.last_operation:
            # Starting a new number after operation
            if self.display == "" or self.display == "0":
                self.display = str(digit)
            else:
                self.display += str(digit)
            self.clear_on_enter = False
        elif self.display == "0" and digit != ".":
            # Replace leading zero
            self.display = str(digit)
        else:
            self.display += digit

    def input_operator(self, op: str):
        """Input an operator (+, -, *, /)."""
        if not self.display:
            return
        self.previous_value = float(self.display)
        self.last_operation = op
        self.clear_on_enter = True
        self.display = ""

    def input_decimal(self):
        """Input decimal point."""
        if "." not in self.display:
            self.display += "."

    def input_percent(self):
        """Calculate percentage of current value or clear and set percent mode."""
        if self.last_operation and self.previous_value is not None:
            # Apply % to the result (divide by 100)
            self.previous_value = self.previous_value / 100
            self.display = str(self.previous_value)
        elif self.display:
            # Toggle sign for negative percentage
            self.display = "-" + self.display
            self.last_operation = "%"

    def compute_result(self) -> float:
        """Compute result of pending operation."""
        if not self.last_operation or self.previous_value is None:
            return 0.0
        
        try:
            if self.last_operation == "+":
                self.display = str(self.previous_value + (self.display if self.display else 0))
            elif self.last_operation == "-":
                self.display = str(self.previous_value - (self.display if self.display else 0))
            elif self.last_operation == "*":
                self.display = str(self.previous_value * (self.display if self.display else 1))
            elif self.last_operation == "/":
                divisor = float(self.display) if self.display else 1
                if divisor == 0:
                    self.display = "Error"
                else:
                    self.display = str(self.previous_value / divisor)
            elif self.last_operation == "%":
                self.previous_value = self.previous_value / 100
                self.display = str(self.previous_value)
        
            self.clear_on_enter = True
            return float(self.display) if self.display != "Error" else 0
        except (ZeroDivisionError, ValueError):
            self.display = "Error"
            return 0

    def input_pi(self):
        """Input pi constant."""
        self.display += "π"
        # Also compute numeric value for internal use
        if self.previous_value is None:
            self.previous_value = 3.141592653589793

    def input_e(self):
        """Input e constant."""
        self.display += "e"
        if self.previous_value is None:
            self.previous_value = 2.718281828459045

    def input_left_paren(self):
        """Input opening parenthesis."""
        self.display += "("

    def input_right_paren(self):
        """Input closing parenthesis - computes if needed."""
        # Simple handling - for now just append and let eval handle it
        if not self.last_operation:
            self.display += ")"
        else:
            # Auto-compute pending operation when ) is pressed (if no number after operator)
            self.compute_result()

    def input_square_root(self):
        """Input square root."""
        try:
            value = float(self.display) if self.display else 0
            if self.last_operation and self.previous_value is not None:
                # Apply sqrt to previous value
                self.previous_value = self.previous_value ** 0.5
                self.display = str(self.previous_value)
            else:
                self.display = f"{value**0.5:.10g}"
        except (ValueError, ZeroDivisionError):
            self.display = "Error"

    def input_toggle_sign(self):
        """Toggle sign of current or previous value."""
        if self.display:
            try:
                num = float(self.display)
                if str(num).startswith("-"):
                    self.display = str(abs(num))
                else:
                    self.display = "-" + self.display
            except ValueError:
                pass

    def input_power(self):
        """Input power (^) operator - handled with brackets."""
        # For simplicity, we'll handle ^ as multiplication for now
        if not self.last_operation or self.previous_value is None:
            self.display += "^"

    def get_display_value(self) -> float:
        """Get numeric value from display (stripping formatting)."""
        try:
            if "π" in self.display:
                return 3.141592653589793
            if "e" in self.display.lower():
                return 2.718281828459045
            return float(self.replace_formatting())
        except (ValueError, TypeError):
            return 0

    def replace_formatting(self) -> str:
        """Return display with formatting replaced by numbers."""
        text = self.display
        # Replace π and e with numeric values if they're standalone
        import re
        text = re.sub(r'(?<![a-zA-Z])π', '3.141592653589793', text)
        text = re.sub(r'e', 'e', text)  # Keep e as is (it's a digit in our notation)
        
        return text

    def get_numeric_display(self) -> str:
        """Get display as numeric string for internal operations."""
        text = self.display.replace("π", "3.141592653589793")
        if not self.display.isdigit() and "." in self.display or (self.display.startswith("-") and self.display[1:].isdigit()):
            # Contains decimal or is negative
            pass
        else:
            text = self.display.replace("π", "3.141592653589793")
        return text

    def to_numeric_value(self) -> float:
        """Convert display to numeric value."""
        text = self.display.replace("π", "3.141592653589793").replace("e", "")
        try:
            return float(text) if text else 0
        except (ValueError, TypeError):
            # Try to parse what we have
            if not self.display or self.display == "":
                return 0
            parts = self.display.split()
            if len(parts) > 1:
                last_part = parts[-1]
                try:
                    return float(last_part.replace("π", "3.141592653589793"))
                except:
                    return 0
            return 0
