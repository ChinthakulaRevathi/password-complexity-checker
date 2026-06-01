from tkinter import *
from tkinter import ttk, messagebox
import re
import random
import string


# Check Password Strength
def check_password(event=None):
    password = password_entry.get()

    if not password:
        result_label.config(text="")
        feedback_label.config(text="")
        strength_bar["value"] = 0
        return

    score = 0
    feedback = []

    # Length
    if len(password) >= 8:
        score += 20
    else:
        feedback.append("• Minimum 8 characters")

    if len(password) >= 12:
        score += 10

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 20
    else:
        feedback.append("• Add uppercase letter")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 20
    else:
        feedback.append("• Add lowercase letter")

    # Numbers
    if re.search(r"\d", password):
        score += 15
    else:
        feedback.append("• Add a number")

    # Special Character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15
    else:
        feedback.append("• Add special character")

    # Bonus for complexity
    if len(set(password)) > 6:
        score += 10

    score = min(score, 100)

    # Strength Levels
    if score < 40:
        strength = "🔴 Weak"
        color = "red"

    elif score < 70:
        strength = "🟠 Medium"
        color = "orange"

    elif score < 90:
        strength = "🟢 Strong"
        color = "green"

    else:
        strength = "💪 Very Strong"
        color = "darkgreen"

    result_label.config(
        text=f"Password Strength: {strength}",
        fg=color
    )

    strength_bar["value"] = score

    feedback_label.config(
        text="\n".join(feedback)
        if feedback
        else "✅ Excellent Password!",
        fg="blue"
    )


# Show/Hide Password
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


# Generate Strong Password
def generate_password():
    chars = (
        string.ascii_letters
        + string.digits
        + "!@#$%^&*"
    )

    password = "".join(
        random.choice(chars)
        for _ in range(14)
    )

    password_entry.delete(0, END)
    password_entry.insert(0, password)

    check_password()


# Copy Password
def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )


# Main Window
root = Tk()
root.title("Password Complexity Checker")
root.geometry("750x600")
root.config(bg="#EAF4FC")

# Title
title = Label(
    root,
    text="🔐 Password Complexity Checker",
    font=("Arial", 22, "bold"),
    bg="#EAF4FC",
    fg="#003366"
)
title.pack(pady=20)

# Password Entry
Label(
    root,
    text="Enter Password",
    font=("Arial", 14),
    bg="#EAF4FC"
).pack()

entry_frame = Frame(root, bg="#EAF4FC")
entry_frame.pack(pady=10)

password_entry = Entry(
    entry_frame,
    font=("Arial", 16),
    width=30,
    show="*"
)
password_entry.grid(row=0, column=0)

show_button = Button(
    entry_frame,
    text="Show",
    command=toggle_password,
    bg="gray",
    fg="white"
)
show_button.grid(row=0, column=1, padx=10)

# Real-time checking
password_entry.bind("<KeyRelease>", check_password)

# Progress Bar
strength_bar = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate"
)
strength_bar.pack(pady=20)

# Result
result_label = Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#EAF4FC"
)
result_label.pack()

# Feedback
feedback_label = Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#EAF4FC",
    justify=LEFT
)
feedback_label.pack(pady=15)

# Buttons Frame
button_frame = Frame(root, bg="#EAF4FC")
button_frame.pack(pady=20)

generate_btn = Button(
    button_frame,
    text="Generate Strong Password",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    padx=10,
    pady=8,
    command=generate_password
)
generate_btn.grid(row=0, column=0, padx=10)

copy_btn = Button(
    button_frame,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#0066CC",
    fg="white",
    padx=10,
    pady=8,
    command=copy_password
)
copy_btn.grid(row=0, column=1, padx=10)

# Footer
footer = Label(
    root,
    text="Cyber Security Internship Project",
    font=("Arial", 10),
    bg="#EAF4FC",
    fg="gray"
)
footer.pack(side=BOTTOM, pady=10)

root.mainloop()