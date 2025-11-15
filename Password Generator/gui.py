import tkinter as tk
from tkinter import ttk, messagebox
import string
from Password import check_strength, generate_password
from csv_utils import save_password_to_csv


class PasswordGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Password Generator")
        self.root.geometry("550x800")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        self.current_password = ""

        self.setup_ui()

    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        title_frame.pack(fill=tk.X)

        title_label = tk.Label(
            title_frame,
            text="🔐 PASSWORD GENERATOR",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        )
        title_label.pack()

        # Main content frame with scrollable area
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Password Length Section
        length_frame = tk.LabelFrame(
            main_frame,
            text="Password Length",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        length_frame.pack(fill=tk.X, pady=10)

        length_control_frame = tk.Frame(length_frame, bg="#f0f0f0")
        length_control_frame.pack(fill=tk.X)

        tk.Label(
            length_control_frame,
            text="Length (4-32):",
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)

        self.length_var = tk.IntVar(value=12)
        length_spinbox = tk.Spinbox(
            length_control_frame,
            from_=4,
            to=32,
            textvariable=self.length_var,
            width=8,
            font=("Arial", 11),
            command=self.update_length_display
        )
        length_spinbox.pack(side=tk.LEFT, padx=5)

        self.length_display = tk.Label(
            length_control_frame,
            text="12",
            bg="#f0f0f0",
            font=("Arial", 10, "bold"),
            fg="#3498db"
        )
        self.length_display.pack(side=tk.LEFT, padx=10)

        # Options Section
        options_frame = tk.LabelFrame(
            main_frame,
            text="Password Options",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        options_frame.pack(fill=tk.X, pady=10)

        self.digits_var = tk.BooleanVar(value=True)
        self.special_var = tk.BooleanVar(value=True)
        self.exclude_similar_var = tk.BooleanVar(value=False)

        tk.Checkbutton(
            options_frame,
            text="✓ Include Digits (0-9)",
            variable=self.digits_var,
            bg="#f0f0f0",
            font=("Arial", 10),
            activebackground="#f0f0f0"
        ).pack(anchor=tk.W, pady=5)

        tk.Checkbutton(
            options_frame,
            text="✓ Include Special Characters (!@#$%...)",
            variable=self.special_var,
            bg="#f0f0f0",
            font=("Arial", 10),
            activebackground="#f0f0f0"
        ).pack(anchor=tk.W, pady=5)

        tk.Checkbutton(
            options_frame,
            text="✓ Exclude Similar Characters (1, I, o, 0, l)",
            variable=self.exclude_similar_var,
            bg="#f0f0f0",
            font=("Arial", 10),
            activebackground="#f0f0f0"
        ).pack(anchor=tk.W, pady=5)

        # Generate Button (STANDALONE)
        generate_btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        generate_btn_frame.pack(fill=tk.X, pady=15)

        generate_btn = tk.Button(
            generate_btn_frame,
            text="🔄 GENERATE PASSWORD",
            command=self.generate_pwd,
            bg="#27ae60",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2",
            padx=20,
            pady=12,
            relief=tk.RAISED,
            bd=2
        )
        generate_btn.pack(fill=tk.X)

        # Generated Password Display
        password_frame = tk.LabelFrame(
            main_frame,
            text="Generated Password",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        password_frame.pack(fill=tk.X, pady=10)

        password_display_frame = tk.Frame(
            password_frame,
            bg="white",
            relief=tk.SUNKEN,
            bd=2
        )
        password_display_frame.pack(fill=tk.X)

        self.password_label = tk.Label(
            password_display_frame,
            text="Click 'GENERATE PASSWORD' to create a password",
            font=("Arial", 11),
            bg="white",
            fg="#2c3e50",
            wraplength=400,
            justify=tk.LEFT,
            pady=15
        )
        self.password_label.pack(fill=tk.BOTH, expand=True, padx=10)

        # Copy Button
        copy_btn = tk.Button(
            password_frame,
            text="📋 Copy to Clipboard",
            command=self.copy_to_clipboard,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            padx=10,
            pady=8
        )
        copy_btn.pack(pady=10)

        # Strength Display
        strength_frame = tk.LabelFrame(
            main_frame,
            text="Password Strength",
            font=("Arial", 11, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50",
            padx=10,
            pady=10
        )
        strength_frame.pack(fill=tk.X, pady=10)

        self.strength_label = tk.Label(
            strength_frame,
            text="No password generated yet",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0",
            fg="#95a5a6"
        )
        self.strength_label.pack(pady=10)

        # Save Button
        save_btn_frame = tk.Frame(main_frame, bg="#f0f0f0")
        save_btn_frame.pack(fill=tk.X, pady=10)

        save_btn = tk.Button(
            save_btn_frame,
            text="💾 SAVE PASSWORD",
            command=self.save_pwd,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            cursor="hand2",
            padx=20,
            pady=12,
            relief=tk.RAISED,
            bd=2
        )
        save_btn.pack(fill=tk.X)

    def update_length_display(self):
        self.length_display.config(text=str(self.length_var.get()))

    def generate_pwd(self):
        try:
            length = self.length_var.get()
            include_digits = self.digits_var.get()
            include_special = self.special_var.get()
            exclude_similar = self.exclude_similar_var.get()

            if length < 4:
                messagebox.showwarning("Invalid Length", "Password must be at least 4 characters.")
                return

            password = generate_password(length, include_digits, include_special, exclude_similar)

            if password is None:
                messagebox.showerror("Error", "Cannot generate password with selected options.")
                return

            self.current_password = password
            self.password_label.config(text=password, fg="#27ae60")

            strength = check_strength(password)
            self.update_strength_display(strength)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def update_strength_display(self, strength):
        strength_colors = {
            "Weak": ("#e74c3c", "🔴 Weak - Not Recommended"),
            "Medium": ("#f39c12", "🟠 Medium - Fair"),
            "Strong": ("#27ae60", "🟢 Strong - Good"),
            "Very Strong": ("#16a085", "💪 Very Strong - Excellent")
        }

        color, label = strength_colors.get(strength, ("#95a5a6", "Unknown"))
        self.strength_label.config(text=label, fg=color)

    def copy_to_clipboard(self):
        if self.current_password:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.current_password)
            messagebox.showinfo("Success", "✅ Password copied to clipboard!")
        else:
            messagebox.showwarning("No Password", "Generate a password first.")

    def save_pwd(self):
        if not self.current_password:
            messagebox.showwarning("No Password", "Generate a password first.")
            return

        try:
            strength = check_strength(self.current_password)
            has_upper = any(char.isupper() for char in self.current_password)
            has_lower = any(char.islower() for char in self.current_password)
            has_numbers = any(char.isdigit() for char in self.current_password)
            has_symbols = any(char in string.punctuation for char in self.current_password)

            save_password_to_csv(
                self.current_password,
                strength,
                len(self.current_password),
                has_upper,
                has_lower,
                has_numbers,
                has_symbols
            )

            messagebox.showinfo("Success", "✅ Password saved to password_data.csv!")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save password: {str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorGUI(root)
    root.mainloop()