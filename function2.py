import tkinter as tk
from tkinter import messagebox

def calculate_total(price, tax, discount):
    tax_amount = price * tax / 100
    total = price + tax_amount - discount
    return total

def on_calculate():
    try:
        prices = entry_prices.get().split(",")
        tax = float(entry_tax.get())
        discount = float(entry_discount.get())
        
        result_text.delete(1.0, tk.END)  # Clear previous results
        
        for p in prices:
            p = p.strip()
            if p:  # Skip empty entries
                price = float(p)
                total = calculate_total(price, tax, discount)
                result_text.insert(tk.END, f"Price: {price:.2f} → Total: {total:.2f}\n")
                
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# Main window
root = tk.Tk()
root.title("💰 Price Calculator")
root.geometry("400x400")
root.config(bg="#1e1e2e")

# Title label
tk.Label(root, text="Price Calculator", font=("Arial", 16, "bold"), fg="white", bg="#1e1e2e").pack(pady=10)

# Input fields
tk.Label(root, text="Enter prices (comma separated):", bg="#1e1e2e", fg="white").pack()
entry_prices = tk.Entry(root, width=40)
entry_prices.pack(pady=5)

tk.Label(root, text="Enter tax (%):", bg="#1e1e2e", fg="white").pack()
entry_tax = tk.Entry(root, width=10)
entry_tax.pack(pady=5)

tk.Label(root, text="Enter discount:", bg="#1e1e2e", fg="white").pack()
entry_discount = tk.Entry(root, width=10)
entry_discount.pack(pady=5)

# Button
tk.Button(root, text="Calculate 🧮", command=on_calculate, bg="#00b894", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Output box
result_text = tk.Text(root, height=10, width=45, bg="#2d3436", fg="white", font=("Consolas", 10))
result_text.pack(pady=10)

root.mainloop()
