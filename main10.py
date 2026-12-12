import tkinter as tk
from tkinter import messagebox
import random

num = random.randint(1, 100)

def check_guess(guess):
    if guess == "Even" and num %2 == 0:
        messagebox.showinfo("Result", "Correct! The number was " + str(num) + ". You win!")
    elif guess == "Odd" and num %2 != 0:
        messagebox.showinfo("Result", "Correct! The number was " + str(num) + ". You win!")
    else:
        messagebox.showinfo("Result", "Wrong! The number was " + str(num) + ". You lose!")

window = tk.Tk()
window.title("Even or Odd")
window.geometry("350x200")

label = tk.Label(
    window,
    text="I have picked a number. Is it Even or Odd?",
    font=("Arial", 12)
)
label.pack(pady=25)

even_button = tk.Button(
    window,
    text="Even",
    font=("Arial", 12),
    command=lambda: check_guess("Even")
)
even_button.pack(pady=5)

odd_button = tk.Button(
    window,
    text="Odd",
    font=("Arial", 12),
    command=lambda: check_guess("Odd"))

odd_button.pack(pady=5)
window.mainloop()