from tkinter import *
from PIL import Image, ImageTk

def Icon(parent):
    icon = Image.open("GUI/Logo.ico")
    icon = ImageTk.PhotoImage(icon)
    parent.iconphoto(True, icon)