from tkinter import *
from tkinter import ttk
from AppBar import App_bar
from datetime import datetime
from tkinter import messagebox
from Colors import Colors
from Database import backend

selected_slot = ""
plate_number = ""
customer_name = ""
phone_number = ""
entry_time = None
slots = {}
# ---> شيلت النافذه
def Check_in(Right_frame, user_id=None): # --> زودت فانكشن
    App_bar(Right_frame, "Check-In and Billing")
    backend.seed_slots([
        "A01", "A02", "A03", "A04", "A05",
        "A06", "A07", "A08", "A09", "A10",
        "A11", "A12", "A13", "A14", "A15"
    ])
    slots_data = backend.get_all_slots()
    slots.clear()
    for row in slots_data:
        slots[row["slot_number"]] = row["status"].capitalize()
    header_frame = Frame(Right_frame, bg=Colors.BG, pady=12, padx=15)
    header_frame.pack(fill=X)
    total = len(slots)
    occupied = list(slots.values()).count("Occupied")
    available = list(slots.values()).count("Available")
    Label(header_frame, text=f'Total: {total}', bg=Colors.YELLOW, fg=Colors.TEXT,
          font=('Segoe UI', 12, 'bold'), pady=8).pack(side=LEFT, fill=X, expand=True, padx=5)
    
    Label(header_frame, text=f'Occupied: {occupied}', bg=Colors.RED, fg=Colors.WHITE,
          font=('Segoe UI', 12, 'bold'), pady=8).pack(side=LEFT, fill=X, expand=True, padx=5)
    
    Label(header_frame, text=f'Available: {available}', bg=Colors.GREEN, fg=Colors.WHITE,
          font=('Segoe UI', 12, 'bold'), pady=8).pack(side=LEFT, fill=X, expand=True, padx=5)

    body_frame = Frame(Right_frame, bg=Colors.BG, padx=15, pady=15)
    body_frame.pack(fill=BOTH, expand=True)
    form_frame = Frame(body_frame, bg=Colors.PANEL,
                       highlightthickness=1, highlightbackground=Colors.HBG)
    form_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
    Label(form_frame, text='🚗 Vehicle Information', bg=Colors.PANEL,
          fg=Colors.TEXT, font=('Segoe UI', 14, 'bold')).pack(anchor='w', padx=15, pady=15)

    Label(form_frame, text='Selected Slot', bg=Colors.PANEL,
          fg=Colors.TEXT, font=('Segoe UI', 11, 'bold')).pack(anchor='w', padx=20)

    slot = ttk.Combobox(form_frame, values=list(slots.keys()),
                        state='readonly', font=('Segoe UI', 11),
                        background=Colors.BGCARD, foreground=Colors.TEXT)
    slot.pack(fill=X, padx=20, pady=5, ipady=5)
    Label(form_frame, text='Plate Number 🚘', bg=Colors.PANEL,
          fg=Colors.TEXT, font=('Segoe UI', 11, 'bold')).pack(anchor='w', padx=20, pady=(8, 0))
    
    plate = Entry(form_frame, font=('Segoe UI', 11),
                  bg=Colors.BGCARD, fg=Colors.TEXT, insertbackground=Colors.TEXT)
    plate.pack(fill=X, padx=20, pady=5, ipady=5)

    Label(form_frame, text='Customer Name', bg=Colors.PANEL,
          fg=Colors.TEXT, font=('Segoe UI', 11, 'bold')).pack(anchor='w', padx=20, pady=(8, 0))

    name = Entry(form_frame, font=('Segoe UI', 11),
                 bg=Colors.BGCARD, fg=Colors.TEXT, insertbackground=Colors.TEXT)
    name.pack(fill=X, padx=20, pady=5, ipady=5)
    Label(form_frame, text='Phone Number 📞', bg=Colors.PANEL,
          fg=Colors.TEXT, font=('Segoe UI', 11, 'bold')).pack(anchor='w', padx=20, pady=(8, 0))
    phone = Entry(form_frame, font=('Segoe UI', 11),
                  bg=Colors.BGCARD, fg=Colors.TEXT, insertbackground=Colors.TEXT)
    phone.pack(fill=X, padx=20, pady=5, ipady=5)
    active_records = backend.get_user_active_parking(user_id) if user_id else []
    if active_records:
        current_record = active_records[0]
        slot.set(current_record["slot_number"])
        plate.insert(0, current_record["plate_number"])
        name.insert(0, current_record["owner_name"])
        phone.insert(0, current_record["phone_number"])
    def save_booking():
        global selected_slot, plate_number, customer_name, phone_number, entry_time
        if slot.get() == "":
            messagebox.showerror("Error", "Please Select a Slot")
            return
        elif slots[slot.get()] == "Occupied":
            messagebox.showerror("Error", "This Slot Is Already Occupied")
            return
        elif plate.get().strip() == "":
            messagebox.showerror("Error", "Please Enter Plate Number")
            return
        elif "_" not in plate.get():
            messagebox.showerror("Error", "Plate Number Must Contain _")
            return
        elif name.get().strip() == "":
            messagebox.showerror("Error", "Please Enter Customer Name")
            return
        elif not name.get().replace(" ", "").isalpha():
            messagebox.showerror("Error", "Name Must Contain Letters Only")
            return
        elif phone.get() == "":
            messagebox.showerror("Error", "Please Enter Phone Number")
            return
        elif not phone.get().isdigit():
            messagebox.showerror("Error", "Phone Must Contain Numbers Only")
            return
        elif len(phone.get()) != 11:
            messagebox.showerror("Error", "Phone Must Be 11 Digits")
            return
        else:
            if user_id is None:
                messagebox.showerror("Error", "Please Login First")
                return
            selected_slot = slot.get()
            plate_number = plate.get().strip().upper()
            customer_name = name.get().strip()
            phone_number = phone.get().strip()
            entry_time = datetime.now()
            selected_slot_id = None
            for row in backend.get_all_slots():
                if row["slot_number"] == selected_slot:
                    selected_slot_id = row["slot_id"]
                    break
            car = backend.get_car_by_plate(plate_number)
            if car:
                car_id = car["car_id"]
            else:
                result = backend.insert_car(
                    plate_number,
                    phone_number,
                    user_id,
                    customer_name
                )
                if not result:
                    messagebox.showerror("Error", "Could Not Save Car Information")
                    return
                car = backend.get_car_by_plate(plate_number)
                car_id = car["car_id"]
            result = backend.park_car(car_id, selected_slot_id)
            if result:
                slots[selected_slot] = "Occupied"
                messagebox.showinfo(
                    "Success",
                    "Booking Confirmed Successfully!"
                )
                for widget in Right_frame.winfo_children():
                    widget.destroy()
                Check_in(Right_frame, user_id)
            else:
                messagebox.showerror(
                    "Error",
                    "This Car Is Already Parked or Slot Is Occupied"
                )
                plate.delete(0, END)
                name.delete(0, END)
                phone.delete(0, END)
                active_records = backend.get_user_active_parking(user_id)
                if active_records:
                    current_record = active_records[0]
                    slot.set(current_record["slot_number"])
                    plate.insert(0, current_record["plate_number"])
                    name.insert(0, current_record["owner_name"])
                    phone.insert(0, current_record["phone_number"])
                else:
                    slot.set("")
    Button(form_frame, text='Confirm Booking',
           bg=Colors.YELLOW, fg=Colors.WHITE,
           activebackground=Colors.ABG,
           font=('Segoe UI', 12, 'bold'),
           bd=0, cursor='hand2',
           command=save_booking).pack(fill=X, padx=20, pady=20, ipady=8)
    right_frame = Frame(body_frame, bg=Colors.BG, width=280)
    right_frame.pack(side=RIGHT, fill=BOTH, padx=(10, 0))
    right_frame.pack_propagate(False)
    instructions = Frame(right_frame, bg=Colors.PANEL,
                         highlightthickness=1, highlightbackground=Colors.HBG)
    instructions.pack(fill=X, pady=(0, 12))
    Label(instructions, text='📋 Booking Instructions',
          bg=Colors.PANEL, fg=Colors.TEXT,
          font=('Segoe UI', 13, 'bold')).pack(anchor='w', padx=15, pady=15)
    Label(instructions,
          text='1. Select an available slot.\n\n'
               '2. Enter vehicle information.\n\n'
               '3. Check customer details.\n\n'
               '4. Confirm your booking.',
          bg=Colors.PANEL, fg=Colors.FG,
          font=('Segoe UI', 10), justify=LEFT).pack(anchor='w', padx=15, pady=(0, 15))
    tips = Frame(right_frame, bg=Colors.PANEL,
                 highlightthickness=1, highlightbackground=Colors.HBG)
    tips.pack(fill=BOTH, expand=True)
    Label(tips, text='💡 Parking Tips',
          bg=Colors.PANEL, fg=Colors.TEXT,
          font=('Segoe UI', 13, 'bold')).pack(anchor='w', padx=15, pady=15)

    Label(tips,
          text='• Make sure the plate number is correct.\n\n'
               '• Choose an available parking slot.\n\n'
               '• Keep your phone number correct.\n\n'
               '• Check all information before booking.',
          bg=Colors.PANEL, fg=Colors.FG,
          font=('Segoe UI', 10), justify=LEFT).pack(anchor='w', padx=15, pady=5)
    steps = Frame(Right_frame, bg=Colors.SIDEBAR, height=48)
    steps.pack(fill=X, side=BOTTOM)
    steps.pack_propagate(False)
    Label(steps,
          text='① Select Slot     →     ② Vehicle Details     →     ③ Confirm Booking',
          bg=Colors.SIDEBAR, fg=Colors.YELLOW,
          font=('Segoe UI', 11, 'bold')).pack(expand=True)