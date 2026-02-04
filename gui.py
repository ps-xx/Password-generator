"""
Password Generator - GUI Version
Author: RIFINOO
License: MIT License

Modern desktop graphical user interface for the password generator using CustomTkinter.
Provides a user-friendly GUI with sliders, checkboxes, and real-time strength analysis.

Role in System:
- Entry point: Run with `python gui.py`
- Uses: generator.py for core password generation
- Features: Modern dark theme, interactive controls, real-time strength feedback
- Dependencies: CustomTkinter, pyperclip
- Use case: Desktop application for users who prefer GUI over CLI
"""

import customtkinter as ctk
import logging
from generator import PasswordGenerator
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

logger = logging.getLogger(__name__)

# Configure CustomTkinter appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PasswordGeneratorGUI:
    """GUI application for password generation."""
    
    def __init__(self):
        """Initialize the GUI application."""
        self.generator = PasswordGenerator()
        self.window = ctk.CTk()
        self.window.title("Professional Password Generator")
        self.window.geometry("600x700")
        self.window.resizable(False, False)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the user interface."""
        # Title
        title = ctk.CTkLabel(
            self.window,
            text="🔐 Password Generator",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=(20, 10))
        
        # Subtitle
        subtitle = ctk.CTkLabel(
            self.window,
            text="Generate secure, cryptographically strong passwords",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        subtitle.pack(pady=(0, 20))
        
        # Length frame
        length_frame = ctk.CTkFrame(self.window)
        length_frame.pack(pady=10, padx=20, fill="x")
        
        length_label = ctk.CTkLabel(
            length_frame,
            text="Password Length:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        length_label.pack(pady=(10, 5))
        
        self.length_var = ctk.IntVar(value=16)
        length_slider = ctk.CTkSlider(
            length_frame,
            from_=4,
            to=64,
            variable=self.length_var,
            command=self.update_length_label
        )
        length_slider.pack(pady=5, padx=20, fill="x")
        
        self.length_display = ctk.CTkLabel(
            length_frame,
            text="16",
            font=ctk.CTkFont(size=16)
        )
        self.length_display.pack(pady=(5, 10))
        
        # Character options frame
        options_frame = ctk.CTkFrame(self.window)
        options_frame.pack(pady=10, padx=20, fill="x")
        
        options_label = ctk.CTkLabel(
            options_frame,
            text="Character Options:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        options_label.pack(pady=(10, 10))
        
        self.uppercase_var = ctk.BooleanVar(value=True)
        self.lowercase_var = ctk.BooleanVar(value=True)
        self.numbers_var = ctk.BooleanVar(value=True)
        self.special_var = ctk.BooleanVar(value=True)
        
        uppercase_check = ctk.CTkCheckBox(
            options_frame,
            text="Uppercase Letters (A-Z)",
            variable=self.uppercase_var
        )
        uppercase_check.pack(pady=5, padx=20, anchor="w")
        
        lowercase_check = ctk.CTkCheckBox(
            options_frame,
            text="Lowercase Letters (a-z)",
            variable=self.lowercase_var
        )
        lowercase_check.pack(pady=5, padx=20, anchor="w")
        
        numbers_check = ctk.CTkCheckBox(
            options_frame,
            text="Numbers (0-9)",
            variable=self.numbers_var
        )
        numbers_check.pack(pady=5, padx=20, anchor="w")
        
        special_check = ctk.CTkCheckBox(
            options_frame,
            text="Special Characters (!@#$%...)",
            variable=self.special_var
        )
        special_check.pack(pady=5, padx=20, anchor="w")
        
        # Generate button
        generate_button = ctk.CTkButton(
            self.window,
            text="Generate Password",
            command=self.generate_password,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=40
        )
        generate_button.pack(pady=20, padx=20, fill="x")
        
        # Password display frame
        password_frame = ctk.CTkFrame(self.window)
        password_frame.pack(pady=10, padx=20, fill="x")
        
        password_label = ctk.CTkLabel(
            password_frame,
            text="Generated Password:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        password_label.pack(pady=(10, 5))
        
        self.password_entry = ctk.CTkEntry(
            password_frame,
            font=ctk.CTkFont(size=14),
            height=40,
            state="readonly"
        )
        self.password_entry.pack(pady=5, padx=20, fill="x")
        
        # Copy button
        copy_button = ctk.CTkButton(
            password_frame,
            text="📋 Copy to Clipboard",
            command=self.copy_to_clipboard,
            font=ctk.CTkFont(size=12),
            height=30,
            fg_color="green",
            hover_color="darkgreen"
        )
        copy_button.pack(pady=(5, 10), padx=20, fill="x")
        
        # Strength analysis frame
        strength_frame = ctk.CTkFrame(self.window)
        strength_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        strength_label = ctk.CTkLabel(
            strength_frame,
            text="Password Strength Analysis:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        strength_label.pack(pady=(10, 5))
        
        self.strength_text = ctk.CTkTextbox(
            strength_frame,
            font=ctk.CTkFont(size=11),
            height=150
        )
        self.strength_text.pack(pady=5, padx=20, fill="both", expand=True)
        self.strength_text.insert("1.0", "Generate a password to see strength analysis...")
        self.strength_text.configure(state="disabled")
        
    def update_length_label(self, value):
        """Update the length display label."""
        self.length_display.configure(text=str(int(value)))
        
    def generate_password(self):
        """Generate a new password and update the UI."""
        length = self.length_var.get()
        include_uppercase = self.uppercase_var.get()
        include_lowercase = self.lowercase_var.get()
        include_numbers = self.numbers_var.get()
        include_special = self.special_var.get()
        
        # Validate at least one option is selected
        if not any([include_uppercase, include_lowercase, include_numbers, include_special]):
            self.show_error("Please select at least one character type!")
            return
        
        # Generate password
        password = self.generator.generate_password(
            length=length,
            include_uppercase=include_uppercase,
            include_lowercase=include_lowercase,
            include_numbers=include_numbers,
            include_special=include_special
        )
        
        if not password:
            self.show_error("Failed to generate password. Please check your settings.")
            return
        
        # Update password display
        self.password_entry.configure(state="normal")
        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)
        self.password_entry.configure(state="readonly")
        
        # Update strength analysis
        strength_data = self.generator.check_strength(password)
        self.update_strength_display(strength_data)
        
        logger.info("Password generated via GUI")
        
    def update_strength_display(self, strength_data: dict):
        """Update the strength analysis display."""
        self.strength_text.configure(state="normal")
        self.strength_text.delete("1.0", "end")
        
        # Format strength display
        display_text = f"Strength: {strength_data['strength']}\n"
        display_text += f"Score: {strength_data['score']}/6\n"
        display_text += f"Length: {strength_data['length']} characters\n"
        display_text += f"Entropy: {strength_data['entropy']} bits\n\n"
        display_text += "Feedback:\n"
        
        for item in strength_data['feedback']:
            display_text += f"  {item}\n"
        
        self.strength_text.insert("1.0", display_text)
        self.strength_text.configure(state="disabled")
        
    def copy_to_clipboard(self):
        """Copy the generated password to clipboard."""
        password = self.password_entry.get()
        if not password:
            self.show_error("No password to copy!")
            return
        
        if CLIPBOARD_AVAILABLE:
            try:
                pyperclip.copy(password)
                # Show success message
                self.show_success("Password copied to clipboard!")
            except Exception as e:
                self.show_error(f"Failed to copy: {e}")
        else:
            self.show_error("Clipboard functionality not available. Install pyperclip.")
            
    def show_error(self, message: str):
        """Show an error message (using a temporary label)."""
        # Create a temporary error label
        error_label = ctk.CTkLabel(
            self.window,
            text=f"⚠ {message}",
            font=ctk.CTkFont(size=12),
            text_color="red"
        )
        error_label.pack(pady=5)
        self.window.after(3000, error_label.destroy)
        
    def show_success(self, message: str):
        """Show a success message (using a temporary label)."""
        # Create a temporary success label
        success_label = ctk.CTkLabel(
            self.window,
            text=f"✓ {message}",
            font=ctk.CTkFont(size=12),
            text_color="green"
        )
        success_label.pack(pady=5)
        self.window.after(2000, success_label.destroy)
        
    def run(self):
        """Start the GUI application."""
        self.window.mainloop()


def main():
    """Main GUI entry point."""
    try:
        app = PasswordGeneratorGUI()
        app.run()
    except Exception as e:
        logger.error(f"GUI error: {e}", exc_info=True)
        print(f"Error starting GUI: {e}")


if __name__ == '__main__':
    main()
