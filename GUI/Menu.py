from tkinter import *
from Colors import Colors 

def Select_button(button):
    for widget in button.master.winfo_children():
        if isinstance(widget, Button):
            widget.config(bg= Colors.YELLOW, fg=Colors.WHITE)
    button.config(bg=Colors.YELLOWABG, fg=Colors.WHITE)
def menu(Window,show_page):
    def Click(button, page):
        Select_button(button)
        show_page(page)
    Main_menu = Frame(Window, bg=Colors.SIDEBAR, width=230)
    Main_menu.pack(side="left", fill="y")
    Main_menu.pack_propagate(False)
    Label(Main_menu, text="🚘", font=("Arial", 70, "bold"),
          bg=Colors.SIDEBAR, fg=Colors.WHITE).pack(pady=(35, 5))
    Label(Main_menu, text="Smart Parking & Valet", font=("Arial", 15, "bold"),
          bg=Colors.SIDEBAR, fg=Colors.WHITE).pack()
    Label(Main_menu, text="Parking System", font=("Arial", 10),
          bg=Colors.SIDEBAR, fg=Colors.FG).pack(pady=5)
    Buttons = {}
    for name in ["📊 Dashboard", "🚘 Check-in", "💳 Check-out"]:
        Buttons[name]=btn = Button(
            Main_menu, text=name, font=("Arial", 12),
            bg= Colors.YELLOW, fg=Colors.WHITE,
            activebackground=Colors.YELLOWABG,
            activeforeground=Colors.WHITE,
            anchor="w", padx=10, pady=15
        )
        btn.config(command=lambda b=btn, p=name: Click(b, p))
        btn.pack(fill="x", padx=15, pady=5)
    return Buttons