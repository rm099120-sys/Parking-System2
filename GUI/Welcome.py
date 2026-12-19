from tkinter import *
from AppBar import App_bar
from Colors import Colors 

def Welcome(Right_frame, show_page):
    App_bar(Right_frame, "Welcome to Smart Parking & Valet")
    Welcome_frame = Frame(Right_frame, bg=Colors.BG)
    Welcome_frame.pack(fill="both", expand=True, padx=35, pady=25)
    Main_card = Frame(
        Welcome_frame,
        bg=Colors.PANEL,
        highlightbackground=Colors.HBG,
        highlightthickness=1
    )
    Main_card.pack(fill="both", expand=True)
    Label(
        Main_card,
        text="🚘",
        font=("Arial", 75),
        bg=Colors.PANEL,
        fg=Colors.TEXT
    ).pack(pady=(55, 10))
    Label(
        Main_card,
        text="Welcome to Smart Parking & Valet!",
        font=("Arial", 28, "bold"),
        bg=Colors.PANEL,
        fg=Colors.TEXT
    ).pack(pady=10)
    Label(
        Main_card,
        text="Your Smart Parking Management System",
        font=("Arial", 16),
        bg=Colors.PANEL,
        fg=Colors.FG
    ).pack(pady=5)
    Label(
        Main_card,
        text="Manage your parking spaces easily and efficiently.",
        font=("Arial", 12),
        bg=Colors.PANEL,
        fg=Colors.TEXT
    ).pack(pady=10)
    Button(
        Main_card,
        text="Get Started  →",
        font=("Arial", 15, "bold"),
        bg=Colors.YELLOW,
        fg=Colors.WHITE,
        activebackground=Colors.ABG,
        activeforeground=Colors.WHITE,
        relief="flat",
        cursor="hand2",
        padx=35,
        pady=12,
        command=lambda: show_page("📊 Dashboard")
    ).pack(pady=30)