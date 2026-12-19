import os
import sys

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
import sqlite3
from tkinter import *
import tkinter.messagebox as messagebox
from PIL import Image, ImageTk, ImageOps
from Menu import menu, Select_button
from DashBoard import Dashboard 
from Icon import Icon
from CheckOut import Check_out
from CheckIn import Check_in
from Welcome import Welcome
from login_page import build_login_frame
from signup_page import build_signup_frame
from Database import backend
from Colors import Colors

Window = Tk()
Window.title("Smart Parking & Valet")
Window.geometry("1200x750")
Window.configure(bg=Colors.BG)
Icon(Window)
is_logged_in = False
Main_frame = Frame(Window, bg=Colors.BG)
Main_frame.pack(fill="both", expand=True)

def show_login():
    for widget in Main_frame.winfo_children():
        widget.destroy()
    login_frame, login_user = build_login_frame(
        Main_frame,
        show_signup,
        login_success
    )
    login_frame.pack(expand=True)

def show_signup():
    for widget in Main_frame.winfo_children():
        widget.destroy()
    signup_frame, signup_user = build_signup_frame(
        Main_frame,
        show_login,
        signup_success
    )
    signup_frame.pack(expand=True)
current_user_id = None

def login_success(username, password):
    global is_logged_in, current_user_id
    success, user_id = backend.verify_user(username, password)
    if success:
        current_user_id = user_id
        is_logged_in = True
        show_home()
    else:
        messagebox.showerror("Login Error", "Wrong username or password")

def signup_success(username, password):
    global is_logged_in, current_user_id
    result = backend.add_user(username, password)
    if result:
        success, user_id = backend.verify_user(username, password)
        if success:
            current_user_id = user_id
            is_logged_in = True
            show_home()
    else:
        messagebox.showwarning("Sign Up", "Username already exists")

def logout():
    global is_logged_in
    is_logged_in = False
    show_login()
def show_home():
    for widget in Main_frame.winfo_children():
        widget.destroy()
    Right_frame = Frame(Main_frame, bg=Colors.BG)
    Right_frame.pack(side="right", fill="both", expand=True)
    Menu_buttons = {}
    def show_page(page):
        if not is_logged_in:
            show_login()
            return
        for widget in Right_frame.winfo_children():
            widget.destroy()
        if page in Menu_buttons:
            Select_button(Menu_buttons[page])
        if page == "📊 Dashboard":
            Dashboard(Right_frame)
            Window.title("NameParking-Dashboard")
        elif page == "💳 Check-out":
            Check_out(Right_frame, current_user_id)
            Window.title("NameParking-Check out")
        elif page== "🚘 Check-in":
            Check_in(Right_frame, current_user_id)
        elif page == "🏠 Welcome":
            Welcome(Right_frame, show_page)
            Window.title("NameParking-Welcome")
    Menu_buttons.update(menu(Main_frame, show_page))
    show_page("🏠 Welcome")
def show_splash():
    for widget in Main_frame.winfo_children():
        widget.destroy()
    splash_image = Image.open("GUI/Splash.png")
    splash_image = ImageOps.contain(splash_image, (1200, 750))
    photo = ImageTk.PhotoImage(splash_image)
    image_label = Label(Main_frame, image=photo, bg=Colors.BG)
    image_label.image = photo
    image_label.pack(fill="both", expand=True)
    Window.after(4000, show_login)
show_splash()
Window.mainloop()