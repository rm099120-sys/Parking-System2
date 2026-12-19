from tkinter import *
import tkinter.messagebox as messagebox
from Colors import Colors


def build_signup_frame(parent, on_back_login, on_signup_success):
    frame = Frame(
        parent,
        bg=Colors.PANEL,
        padx=32,
        pady=28,
        highlightbackground=Colors.HBG,
        highlightthickness=1,
    )

    Label(
        frame,
        text="Create Account",
        bg=Colors.PANEL,
        fg=Colors.TEXT,
        font=("Arial", 22, "bold"),
    ).pack(pady=(0, 16))

    Label(
        frame,
        text="Username",
        bg=Colors.PANEL,
        fg=Colors.FG,
        font=("Arial", 11, "bold"),
    ).pack(anchor="w")

    signup_user = Entry(
        frame,
        width=30,
        font=("Arial", 12),
        relief=SOLID,
        bd=1,
        bg=Colors.BGCARD,
        fg=Colors.TEXT,
        insertbackground=Colors.TEXT
    )
    signup_user.pack(pady=(4, 12), ipady=6)

    Label(
        frame,
        text="Password",
        bg=Colors.PANEL,
        fg=Colors.FG,
        font=("Arial", 11, "bold"),
    ).pack(anchor="w")

    signup_pass = Entry(
        frame,
        width=30,
        font=("Arial", 12),
        relief=SOLID,
        bd=1,
        show="*",
        bg=Colors.BGCARD,
        fg=Colors.TEXT,
        insertbackground=Colors.TEXT
    )
    signup_pass.pack(pady=(4, 12), ipady=6)

    Label(
        frame,
        text="Confirm Password",
        bg=Colors.PANEL,
        fg=Colors.FG,
        font=("Arial", 11, "bold"),
    ).pack(anchor="w")

    signup_confirm = Entry(
        frame,
        width=30,
        font=("Arial", 12),
        relief=SOLID,
        bd=1,
        show="*",
        bg=Colors.BGCARD,
        fg=Colors.TEXT,
        insertbackground=Colors.TEXT
    )
    signup_confirm.pack(pady=(4, 14), ipady=6)

    signup_msg = Label(
        frame,
        text="",
        bg=Colors.PANEL,
        fg=Colors.RED,
        font=("Arial", 10, "bold")
    )
    signup_msg.pack(pady=(0, 8))

    def handle_create(event=None):
        username = signup_user.get().strip()
        password = signup_pass.get()
        confirm_password = signup_confirm.get()

        if not username or not password or not confirm_password:
            signup_msg.config(
                text="Please fill all fields",
                fg=Colors.RED
            )

            messagebox.showwarning(
                "System",
                "Please fill all fields"
            )
            return

        if len(password) < 8:
            signup_msg.config(
                text="Password must be at least 8 characters",
                fg=Colors.RED
            )

            messagebox.showwarning(
                "System",
                "Password must be at least 8 characters"
            )
            return

        if password != confirm_password:
            signup_msg.config(
                text="Passwords do not match",
                fg=Colors.RED
            )

            messagebox.showerror(
                "Sign Up",
                "Passwords do not match"
            )
            return

        signup_msg.config(text="", fg=Colors.GREEN)

        if callable(on_signup_success):
            on_signup_success(username, password)

    for entry in (signup_user, signup_pass, signup_confirm):
        entry.bind("<Return>", handle_create)

    Button(
        frame,
        text="Create Account",
        width=26,
        font=("Arial", 12, "bold"),
        bg=Colors.YELLOW,
        fg=Colors.WHITE,
        activebackground=Colors.YELLOWABG,
        activeforeground=Colors.WHITE,
        relief=FLAT,
        cursor="hand2",
        command=handle_create,
    ).pack(ipady=6)

    Button(
        frame,
        text="Back to Login",
        width=26,
        font=("Arial", 10, "bold"),
        bg=Colors.MENUBG,
        fg=Colors.TEXT,
        activebackground=Colors.HBG,
        activeforeground=Colors.TEXT,
        relief=FLAT,
        cursor="hand2",
        command=on_back_login,
    ).pack(pady=(8, 0), ipady=5)

    return frame, signup_user