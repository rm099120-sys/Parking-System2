from tkinter import *
import tkinter.messagebox as messagebox
from Colors import Colors


def build_login_frame(parent, on_go_signup, on_login_success):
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
        text="Login",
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

    login_user = Entry(
        frame,
        width=30,
        font=("Arial", 12),
        relief=SOLID,
        bd=1,
        bg=Colors.BGCARD,
        fg=Colors.TEXT,
        insertbackground=Colors.TEXT
    )
    login_user.pack(pady=(4, 12), ipady=6)

    Label(
        frame,
        text="Password",
        bg=Colors.PANEL,
        fg=Colors.FG,
        font=("Arial", 11, "bold"),
    ).pack(anchor="w")

    login_pass = Entry(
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
    login_pass.pack(pady=(4, 14), ipady=6)

    login_msg = Label(
        frame,
        text="",
        bg=Colors.PANEL,
        fg=Colors.RED,
        font=("Arial", 10, "bold")
    )
    login_msg.pack(pady=(0, 8))

    def handle_login(event=None):
        username = login_user.get().strip()
        password = login_pass.get()

        if not username or not password:
            login_msg.config(
                text="Please enter username and password",
                fg=Colors.RED
            )

            messagebox.showwarning(
                "System",
                "Please enter username and password"
            )

            if not username:
                login_user.focus_set()
            else:
                login_pass.focus_set()

            return

        login_msg.config(text="", fg=Colors.GREEN)

        if callable(on_login_success):
            on_login_success(username, password)

    login_user.bind(
        "<Return>",
        lambda event: login_pass.focus_set()
    )

    login_pass.bind("<Return>", handle_login)

    Button(
        frame,
        text="Login",
        width=26,
        font=("Arial", 12, "bold"),
        bg=Colors.YELLOW,
        fg=Colors.WHITE,
        activebackground=Colors.YELLOWABG,
        activeforeground=Colors.WHITE,
        relief=FLAT,
        cursor="hand2",
        command=handle_login,
    ).pack(ipady=6)

    Button(
        frame,
        text="Sign Up",
        width=26,
        font=("Arial", 10, "bold"),
        bg=Colors.MENUBG,
        fg=Colors.TEXT,
        activebackground=Colors.HBG,
        activeforeground=Colors.TEXT,
        relief=FLAT,
        cursor="hand2",
        command=on_go_signup,
    ).pack(pady=(8, 0), ipady=5)

    return frame, login_user