from tkinter import *
from AppBar import App_bar
from Colors import Colors
from Database import backend

def Dashboard(Right_frame):
    App_bar(Right_frame, "Management Dashboard")
    slots_data = backend.get_all_slots()
    slots = {}
    for row in slots_data:
        slots[row["slot_number"]] = row["status"].capitalize()
    Statu_slots = Frame(Right_frame, bg=Colors.BG)
    Statu_slots.pack(fill="x", padx=20, pady=20)
    total = len(slots)
    available = list(slots.values()).count("Available")
    occupied = list(slots.values()).count("Occupied")
    cards = [
        ("Total Slots", total, Colors.TEXT),
        ("Available Slots", available, Colors.GREEN),
        ("Occupied Slots", occupied, Colors.RED),
    ]
    for title, number, color in cards:
        card = Frame(Statu_slots, bg=Colors.PANEL, height=150)
        card.pack(side="left", fill="both", expand=True, padx=10)
        card.pack_propagate(False)
        Label(card, text=title, font=("Arial", 14, "bold"),
              bg=Colors.PANEL, fg=Colors.TEXT).pack(pady=(25, 10))
        
        Label(card, text=number, font=("Arial", 30, "bold"),
              bg=Colors.PANEL, fg=color).pack()
        
    Parking_section = Frame(Right_frame, bg=Colors.BG)
    Parking_section.pack(fill="x", padx=25, pady=10)

    Label(Parking_section, text="🅿️ Parking Spaces",
          font=("Arial", 20, "bold"), bg=Colors.BG,
          fg=Colors.TEXT).pack(anchor="w", pady=10)
    colors = {
        "Available": Colors.GREEN,
        "Occupied": Colors.RED,
    }
    Slots_frame = Frame(Parking_section, bg=Colors.BG)
    Slots_frame.pack(fill="x")
    for i in range(5):
        Slots_frame.grid_columnconfigure(i, weight=1)
    for index, (slot, status) in enumerate(slots.items()):
        color = colors[status]
        Slot_card = Frame(Slots_frame, bg=Colors.PARKING_BG, height=85)
        Slot_card.grid(row=index // 5, column=index % 5,
                       padx=9, pady=7, sticky="ew")
        Slot_card.grid_propagate(False)

        Label(Slot_card, text="🚘", font=("Arial", 20),
              bg=Colors.PARKING_BG, fg=Colors.TEXT).pack(pady=(3, 0))

        Label(Slot_card, text=slot, font=("Arial", 11, "bold"),
              bg=Colors.PARKING_BG, fg=Colors.TEXT).pack()

        Label(Slot_card, text="● " + status, font=("Arial", 9, "bold"),
              bg=Colors.PARKING_BG, fg=color).pack()
    Legend = Frame(Parking_section, bg=Colors.BG)
    Legend.pack(pady=8)
    for status in ["Available", "Occupied"]:
        Label(Legend, text="● " + status,
              font=("Arial", 10, "bold"),
              bg=Colors.BG, fg=colors[status]).pack(side="left", padx=15)