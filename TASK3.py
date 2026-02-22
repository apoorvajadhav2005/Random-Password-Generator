import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            result_var.set("Enter valid length")
            return

        characters = ""

        if letters_var.get():
            characters += string.ascii_letters

        if numbers_var.get():
            characters += string.digits

        if symbols_var.get():
            characters += string.punctuation

        exclude_chars = exclude_entry.get()
        characters = ''.join(c for c in characters if c not in exclude_chars)

        if not characters:
            result_var.set("Select character types")
            return

        password = ''.join(random.choice(characters) for _ in range(length))
        result_var.set(password)

        check_strength(password)

    except ValueError:
        result_var.set("Invalid length")

def copy_password():
    password = result_var.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)

def check_strength(password):
    strength = 0

    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    if len(password) >= 12:
        strength += 1

    if strength <= 2:
        strength_var.set("Weak")
    elif strength == 3:
        strength_var.set("Moderate")
    else:
        strength_var.set("Strong")

# --- UI Setup ---

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x350")
root.resizable(False, False)

# Length
tk.Label(root, text="Password Length:").pack()
length_entry = tk.Entry(root)
length_entry.pack()

# Options
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Letters", variable=letters_var).pack()
tk.Checkbutton(root, text="Include Numbers", variable=numbers_var).pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbols_var).pack()

# Exclude characters
tk.Label(root, text="Exclude Characters:").pack()
exclude_entry = tk.Entry(root)
exclude_entry.pack()

# Buttons
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)
tk.Button(root, text="Copy to Clipboard", command=copy_password).pack()

# Result
result_var = tk.StringVar()
tk.Label(root, text="Generated Password:").pack()
tk.Entry(root, textvariable=result_var, width=30).pack()

# Strength
strength_var = tk.StringVar()
tk.Label(root, text="Strength:").pack()
tk.Label(root, textvariable=strength_var, font=("Arial", 12)).pack()

root.mainloop()