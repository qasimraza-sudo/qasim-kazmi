import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("login System")
root.geometry("950x600")
root.config(bg="#f5e7e7")

tk.Label(root, text=" Login system ", font=("Arial", 16, "bold"), bg="#dfe6e9", fg="#2d3436").pack(pady=10)

tk.Label(root, text="Username:", bg="#dfe6e9").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password:", bg="#dfe6e9").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()
def login():
    user = username_entry.get().strip()
    pwd = password_entry.get().strip()



tk.Button(root, text="Login", width=15, bg="#74b9ff", command=login).pack(pady=10)
root.mainloop()