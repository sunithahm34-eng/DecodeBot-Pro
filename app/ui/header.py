import customtkinter as ctk
from datetime import datetime

from app.ui.theme import *


class Header(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(
            parent,
            height=60,
            fg_color=SIDEBAR
        )

        self.pack_propagate(False)

        self.create_widgets()

    def create_widgets(self):

        self.title = ctk.CTkLabel(
            self,
            text="🤖 DecodeBot Pro",
            font=("Helvetica", 20, "bold"),
            text_color=TEXT
        )

        self.title.pack(side="left", padx=20)

        self.status = ctk.CTkLabel(
            self,
            text="🟢 Online",
            font=("Helvetica", 14),
            text_color=SUCCESS
        )

        self.status.pack(side="left", padx=15)

        self.clock = ctk.CTkLabel(
            self,
            text="",
            font=("Helvetica", 14),
            text_color=TEXT
        )

        self.clock.pack(side="right", padx=20)

        self.update_clock()

    def update_clock(self):

        current = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")

        self.clock.configure(text=current)

        self.after(1000, self.update_clock)