import tkinter as tk
from tkinter import messagebox

def show_notification():
    phone_number = entry.get()
    if phone_number.strip() == "":
        messagebox.showinfo("Info", "Please enter a phone number.")
    else:
        # Create a floating notification window
        notif = tk.Toplevel()
        notif.title("Notification")
        notif.configure(bg="#ffe6e6")
        notif.resizable(False, False)
        notif.attributes("-topmost", True)

        # Get screen size
        screen_width = notif.winfo_screenwidth()
        screen_height = notif.winfo_screenheight()

        width = 400
        height = 100
        x = screen_width - width - 20
        y = screen_height - height - 60
        notif.geometry(f"{width}x{height}+{x}+{y}")

        # Close button
        close_btn = tk.Button(notif, text="X", command=notif.destroy,
                              bg="#ffe6e6", fg="#cc0000", bd=0,
                              font=("Arial", 14, "bold"))
        close_btn.place(x=370, y=5)

        # Message
        message = tk.Label(
            notif,
            text=f"⚠️ Hacked the account of {phone_number}!\nPassword stolen 💀",
            bg="#ffe6e6", fg="#cc0000", font=("Arial", 12)
        )
        message.pack(pady=20)

# Main window
root = tk.Tk()
root.title("Phone Number Input")

tk.Label(root, text="Enter phone number:").pack(pady=10)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

tk.Button(root, text="Submit", command=show_notification).pack(pady=10)

root.mainloop()
