import pywhatkit as kit
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import time

# Load contacts
try:
    contacts = pd.read_csv("Newww-Sheet1.csv", dtype=str)  # Force all columns as string
    # Strip extra spaces from column headers
    contacts.columns = contacts.columns.str.strip()
except FileNotFoundError:
    print("Newww-Sheet1.csv not found! Put the file in the same folder as this script.")
    exit()

# Function to send messages
def send_messages():
    user_message = message_text.get("1.0", tk.END).strip()
    if not user_message:
        messagebox.showerror("Error", "Please type a message first!")
        return
    
    for index, row in contacts.iterrows():
        # Strip spaces from name and phone
        name = row['name'].strip()
        phone = row['phone'].strip()
        # Automatically prepend name
        message = f"Hi {name}, {user_message}"
        
        # Send via WhatsApp Web
        kit.sendwhatmsg_instantly(
            phone_no=f"+91{phone}",  # change +91 if outside India
            message=message,
            wait_time=15,  # seconds to wait before sending
            tab_close=True
        )
        time.sleep(5)  # small delay to prevent WhatsApp flagging
        
    messagebox.showinfo("Success", "Messages sent to all contacts!")

# GUI setup
root = tk.Tk()
root.title("WhatsApp Message Sender")
root.geometry("500x300")

tk.Label(root, text="Type your message below (name will be added automatically):").pack(pady=10)
message_text = tk.Text(root, height=8, width=60)
message_text.pack(pady=10)

send_button = tk.Button(root, text="Send Messages", command=send_messages, bg="green", fg="white", font=("Arial", 12))
send_button.pack(pady=10)

root.mainloop()
