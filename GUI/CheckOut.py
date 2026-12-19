from tkinter import *
from AppBar import App_bar
from tkinter import messagebox
from Colors import Colors 
from datetime import datetime
import CheckIn
from Database import backend

def Check_out(Right_frame, user_id=None):
    App_bar(Right_frame, "Check-Out and Billing")
    Content_frame = Frame(Right_frame, bg=Colors.BG)
    Content_frame.pack(fill="both", expand=True, padx=30, pady=15)
    Summary_frame = Frame(
        Content_frame,
        bg=Colors.PANEL,
        highlightbackground=Colors.HBG,
        highlightthickness=2
        )
    Summary_frame.pack(fill="both", expand=True, padx=40, pady=10)
    Label(
        Summary_frame,
        text="Vehicle Check-Out & Summary",
        font=("Arial", 23, "bold"),
        bg=Colors.PANEL,
        fg=Colors.TEXT
        ).pack(pady=(15, 20))
    def Info_card(parent, title, value, icon):
        Card = Frame(
            parent,
            bg=Colors.BGCARD,
            highlightbackground=Colors.HBG,
            highlightthickness=1
            )
        Card.pack(side="left", fill="both", expand=True, padx=7, pady=5)
        Label(
            Card,
            text=icon,
            font=("Arial", 25),
            bg=Colors.BGCARD,
            fg=Colors.YELLOW
            ).pack(side="left", padx=15)
        Info_frame = Frame(Card, bg=Colors.BGCARD)
        Info_frame.pack(side="left", expand=True)
        Label(
            Info_frame,
            text=title,
            font=("Arial", 12),
            bg=Colors.BGCARD,
            fg=Colors.TEXT
            ).pack(anchor="w")
        value_label = Label(
            Info_frame,
            text=value,
            font=("Arial", 18, "bold"),
            bg=Colors.BGCARD,
            fg=Colors.TEXT
            )
        value_label.pack(anchor="w")
        return Card, value_label
    Row1 = Frame(Summary_frame, bg=Colors.PANEL)
    Row1.pack(fill="both", expand=True, padx=15)
    active_records = backend.get_user_active_parking(user_id) if user_id else []
    current_record = None
    if active_records:
        current_record = active_records[0]
        Slot_card, Slot_value = Info_card(
            Row1, "Slot",
            current_record["slot_number"] if current_record else "--",
            "🅿"
        )
    Plate_card, Plate_value = Info_card(
        Row1, "Plate Number",
        current_record["plate_number"] if current_record else "--",
        "🚘"
    )
    Row2 = Frame(Summary_frame, bg=Colors.PANEL)
    Row2.pack(fill="both", expand=True, padx=15)
    Entry_card, Entry_value = Info_card(Row2, "Entry Time", "--", "🕒")
    Exit_card, Exit_value = Info_card(Row2, "Exit Time", "--", "🚪")
    Row3 = Frame(Summary_frame, bg=Colors.PANEL)
    Row3.pack(fill="both", expand=True, padx=15)
    Duration_card, Duration_value = Info_card(Row3, "Duration", "--", "⏱️")
    Fee_card, Fee_value = Info_card(Row3, "Total Fee", "0 EGP", "💰")
    Amount_frame = Frame(
        Summary_frame,
        bg=Colors.BGCARD,
        highlightbackground=Colors.HBG,
        highlightthickness=1
        )
    Amount_frame.pack(fill="both", expand=True, padx=22, pady=8)
    Amount_value = Label(
        Amount_frame,
        text="Amount Due: 0 EGP",
        font=("Arial", 22, "bold"),
        bg=Colors.BGCARD,
        fg=Colors.TEXT
        )
    Amount_value.pack(expand=True)
    def complete_checkout():
        if current_record is None:
            messagebox.showerror("Error", "No Active Parking Found!")
            return
        exit_time = datetime.now()
        exit_str = exit_time.strftime("%Y-%m-%d %H:%M:%S")
        entry_time = datetime.strptime(
            current_record["entry_time"],
            "%Y-%m-%d %H:%M:%S"
        )
        duration = exit_time - entry_time
        total_minutes = int(duration.total_seconds() // 60)
        hours = total_minutes // 60
        minutes = total_minutes % 60
        total_fee = (total_minutes / 60) * 100
        total_fee = min(300, round(total_fee, 2))
        result = backend.exit_car(
            current_record["record_id"],
            hourly_rate=100,
            exit_time=exit_str
        )
        if result:
            Entry_value.config(
                text=entry_time.strftime("%I:%M %p")
            )
            Exit_value.config(
                text=exit_time.strftime("%I:%M %p")
            )
            Duration_value.config(
                text=f"{hours} Hours, {minutes} Minutes"
            )
            Fee_value.config(
                text=f"{total_fee} EGP"
            )
            Amount_value.config(
                text=f"Amount Due: {total_fee} EGP"
            )
            messagebox.showinfo(
                "Success",
                "Check-Out Completed Successfully!"
            )
        else:
            messagebox.showerror(
                "Error",
                "Could Not Complete Check-Out"
            )
    Button(
        Summary_frame,
        text="Complete Check-Out & Free Slot",
        font=("Arial", 15, "bold"),
        bg=Colors.YELLOW,
        fg=Colors.WHITE,
        activebackground=Colors.YELLOWABG,
        activeforeground=Colors.WHITE,
        relief="flat",
        cursor="hand2",
        command=complete_checkout
    ).pack(fill="both", expand=True, padx=22, pady=(5, 15))
