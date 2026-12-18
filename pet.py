import pygame
from PIL import Image, ImageTk
import tkinter as tk

window = tk.Tk()
window.geometry("600x400")
window.title("Pet")

img_store = tk.Label(window, bg = "white")
img_store.pack(fill = "both", expand = "True")

def pet():
    img = Image.open("111MS.png")
    img = img.resize((300, 300))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic

    timer = 0

    def update_timer():
        nonlocal timer
        timer += 1
        if timer == 5:
            tk.Label(window, text="Must Feed NOW").pack(side="top", padx=5)
        else:
            window.after(1000, update_timer)

    window.after(1000, update_timer)
    tk.Button(button, text="Feed", command = food).pack(side="bottom", padx=5)

def food():
    global timer
    timer = 0
    img = Image.open("111MS.png")
    img = img.resize((300, 300))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic



button = tk.Frame(window)
button.pack(pady=10)
tk.Button(button, text="Pet", command = pet).pack(side="bottom", padx=5)
win = tk.Frame(window)
win.pack(pady=10)
window.mainloop()