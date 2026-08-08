import tkinter as tk
from tkinter import messagebox
import subprocess
import hashlib

USERNAME = "Abhi"
PASSWORD_HASH = hashlib.sha256(
    "1234".encode()
).hexdigest()
root = tk.Tk()

root.title("Login")
root.geometry("350x220")
root.resizable(False, False)

tk.Label(
    root,
    text="SMART EXPENSE TRACKER",
    font=("Arial",16,"bold")
).pack(pady=15)

tk.Label(root,text="Username").pack()

username_entry = tk.Entry(root,width=25)
username_entry.pack()

tk.Label(root,text="Password").pack()

password_entry = tk.Entry(root,width=25,show="*")
password_entry.pack()


def login():

    username = username_entry.get().strip()
    password = password_entry.get()

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    if username == "admin" and password_hash == PASSWORD_HASH:

        messagebox.showinfo(
            "Success",
            "Login Successful!"
        )

        root.destroy()

        subprocess.Popen(
            ["python", "gui.py"]
        )

    else:

        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )


tk.Button(
    root,
    text="Login",
    width=20,
    bg="green",
    fg="white",
    command=login
).pack(pady=20)

root.mainloop()