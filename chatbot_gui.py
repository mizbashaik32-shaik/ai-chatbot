import tkinter as tk
from tkinter import scrolledtext
import json
import random
from datetime import datetime

with open("responses.json", "r") as file:
    responses = json.load(file)

unknown = [
    "Sorry, I didn't understand.",
    "Can you ask differently?",
    "I'm still learning.",
    "Please ask another question."
]

def send_message():
    user = entry.get().lower()

    if user == "":
        return

    chat.insert(tk.END, "You: " + user + "\n")

    if user == "bye":
        bot = "Goodbye!"
        chat.insert(tk.END, "Bot: " + bot + "\n")
        root.after(1000, root.destroy)
        return

    elif "time" in user:
        bot = datetime.now().strftime("%H:%M:%S")

    elif "date" in user:
        bot = datetime.now().strftime("%d-%m-%Y")

    elif user in responses:
        bot = responses[user]

    else:
        bot = random.choice(unknown)

    chat.insert(tk.END, "Bot: " + bot + "\n\n")

    entry.delete(0, tk.END)


root = tk.Tk()
root.title("AI Chatbot")
root.geometry("500x550")
root.config(bg="#f2f2f2")

title = tk.Label(
    root,
    text="🤖 AI Chatbot",
    font=("Arial", 20, "bold"),
    bg="#f2f2f2",
    fg="#ff5722"
)
title.pack(pady=10)

chat = scrolledtext.ScrolledText(
    root,
    width=55,
    height=20,
    font=("Arial", 11)
)
chat.pack(pady=10)

entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 14)
)
entry.pack(pady=10)

button = tk.Button(
    root,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#ff5722",
    fg="white",
    width=10,
    command=send_message
)
button.pack(pady=10)

chat.insert(tk.END, "Bot: Hello! Type your message.\n\n")

root.mainloop()