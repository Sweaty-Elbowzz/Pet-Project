import pygame
from PIL import Image, ImageTk
import tkinter as tk

window = tk.Tk()
window.geometry("600x500")
window.title("Pet")

img_store = tk.Label(window, bg = "white")
img_store.pack(fill = "both", expand = "True")

timer = 0
label = None

def pet():
    global img_store

    img = Image.open("111MS.png")
    img = img.resize((300, 300))
    pic = ImageTk.PhotoImage(img)

    img_store.config(image=pic)
    img_store.image = pic

    update_timer()


def update_timer():
    global timer, label

    timer += 1

    if timer == 5:
        if label is None:
            label = tk.Label(window, text="Must Feed NOW")
            label.pack(side="top", padx=5)
    else:
        window.after(1000, update_timer)


def food():
    global timer, label
    timer = 0
    if label is not None:
        label.destroy()
        label = None

    update_timer()
    



button = tk.Frame(window)
button.pack(pady=10)
tk.Button(button, text="Pet", command = pet).pack(side="bottom", padx=5)
tk.Button(button, text="Feed", command = food).pack(side="bottom", padx=5)
win = tk.Frame(window)
win.pack(pady=10)
window.mainloop()