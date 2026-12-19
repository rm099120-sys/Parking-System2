from tkinter import *
from Colors import Colors 

def App_bar(parent, subtitle):
    App_bar = Frame(parent, bg= Colors.BG, height=120)
    App_bar.pack(fill="x")
    App_bar.pack_propagate(False)
    Label(App_bar, text="Parking System",
          font=("Arial", 30, "bold"), bg= Colors.BG, fg=Colors.TEXT
          ).place(relx=0.5, rely=0.5, anchor="center")
    Label(App_bar, text=subtitle,
          font=("Arial", 15), bg= Colors.BG, fg=Colors.TEXT
          ).place(relx=0.5, rely=0.90, anchor="center")
    Label(App_bar, text="🚘", font=('Segoe UI Emoji', 50),
          bg= Colors.BG, fg=Colors.TEXT
          ).place(relx=0.90, rely=0.4, anchor="w")
    Label(App_bar, text="🟢 Online", font=("Arial", 12, "bold"),
          bg=Colors.GREEN, fg=Colors.WHITE
          ).place(relx=0.1, rely=0.5, anchor="e")