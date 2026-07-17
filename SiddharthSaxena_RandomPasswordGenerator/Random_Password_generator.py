import secrets
import string
import tkinter as tk
from tkinter import messagebox


def generate_password():
    # 1. Get the desired length from the entry box
    try:
        length = int(length_entry.get())
        if length < 4 or length > 32:
            messagebox.showerror(
                "Error", "Please enter a length between 4 and 32."
            )
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    # 2. Build the character pool based on checkboxes
    char_pool = ""
    if use_letters.get():
        char_pool += string.ascii_letters
    if use_numbers.get():
        char_pool += string.digits
    if use_symbols.get():
        char_pool += string.punctuation

    # Safety check if no boxes are checked
    if not char_pool:
        messagebox.showerror("Error", "Select at least one character type.")
        return

    # 3. Securely generate the password
    password = "".join(secrets.choice(char_pool) for _ in range(length))

    # 4. Display the password in the disabled entry box
    password_entry.config(state="normal")
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    password_entry.config(state="readonly")


def copy_to_clipboard():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Success", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "Generate a password first.")


# --- UI Setup ---
root = tk.Tk()
root.title("Password Generator")
root.geometry("380x420")
root.config(padx=20, pady=20)

# Title Label
title_label = tk.Label(
    root, text="Secure Password Generator", font=("Helvetica", 14, "bold")
)
title_label.pack(pady=(0, 15))

# Password Length Section
length_frame = tk.Frame(root)
length_frame.pack(pady=10)
length_label = tk.Label(
    length_frame, text="Password Length (4-32):", font=("Helvetica", 10)
)
length_label.pack(side="left", padx=5)
length_entry = tk.Entry(length_frame, width=5, font=("Helvetica", 10))
length_entry.insert(0, "12")  # Default length
length_entry.pack(side="left", padx=5)

# Checkbox Variables
use_letters = tk.BooleanVar(value=True)
use_numbers = tk.BooleanVar(value=True)
use_symbols = tk.BooleanVar(value=True)

# Checkbox UI elements
cb_letters = tk.Checkbutton(
    root, text="Include Letters (a-z, A-Z)", variable=use_letters
)
cb_letters.pack(anchor="w", padx=40, pady=2)

cb_numbers = tk.Checkbutton(root, text="Include Numbers (0-9)", variable=use_numbers)
cb_numbers.pack(anchor="w", padx=40, pady=2)

cb_symbols = tk.Checkbutton(
    root, text="Include Symbols (!@#$...)", variable=use_symbols
)
cb_symbols.pack(anchor="w", padx=40, pady=2)

# Action Buttons
gen_button = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="#4CAF50",
    fg="white",
    font=("Helvetica", 10, "bold"),
    padx=10,
    pady=5,
)
gen_button.pack(pady=15)

# Output Box (Read-only so users can't accidentally type over it)
password_entry = tk.Entry(
    root,
    font=("Courier", 12),
    justify="center",
    width=25,
    state="readonly",
    readonlybackground="white",
)
password_entry.pack(pady=5)

copy_button = tk.Button(
    root, text="Copy to Clipboard", command=copy_to_clipboard, pady=3
)
copy_button.pack(pady=5)

# Start the application loop
root.mainloop()