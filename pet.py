import pygame
from PIL import Image, ImageTk
import tkinter as tk

window = tk.Tk()
window.geometry("800x600")
window.title("Pet")

img_store = tk.Label(window, bg = "white")
img_store.pack(fill = "both", expand = "True")

def pet():
    img = Image.open("111MS.png")
    img = img.resize((450, 450))
    pic = ImageTk.PhotoImage(img)
    img_store.config(image=pic)
    img_store.image = pic

button = tk.Frame(window)
button.pack(pady=10)
tk.Button(button, text="Pet", command = pet).pack(side="bottom", padx=5)
win = tk.Frame(window)
win.pack(pady=10)
window.mainloop()