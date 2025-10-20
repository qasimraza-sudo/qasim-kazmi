import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            value = eval(screen.get())
            screen.set(value)
        except Exception:
            screen.set("Error")
    elif text == "C":
        screen.set("")
    else:
        screen.set(screen.get() + text)

root = tk.Tk()
root.title("Qasim the hacker Calculator")

screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="lucida 20 bold")
entry.pack(fill=tk.BOTH, ipadx=8, padx=10, pady=10)

buttons = [
    "7", "8", "9", "+",
    "4", "5", "6", "-",
    "1", "2", "3", "*",
    "C", "0", "=", "/"
]

frame = tk.Frame(root)
frame.pack()

for i, text in enumerate(buttons):
    btn = tk.Button(frame, text=text, font="lucida 15 bold", width=5, height=2)
    btn.grid(row=i//4, column=i%4)
    btn.bind("<Button-1>", click)

root.mainloop()
