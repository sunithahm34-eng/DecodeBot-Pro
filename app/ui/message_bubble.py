import customtkinter as ctk
from datetime import datetime
from app.ui.theme import *


class MessageBubble(ctk.CTkFrame):

    def __init__(self, parent, text, sender):

        super().__init__(
            parent,
            fg_color="transparent"
        )

        if sender == "user":
            bubble_color = PRIMARY
            anchor = "e"
            name = "You"
        else:
            bubble_color = "#2F3542"
            anchor = "w"
            name = "DecodeBot"

        time = datetime.now().strftime("%I:%M %p")

        header = ctk.CTkLabel(
            self,
            text=f"{name} • {time}",
            text_color=TEXT_SECONDARY,
            font=("Helvetica", 11)
        )

        header.pack(anchor=anchor, padx=18)

        bubble = ctk.CTkLabel(
            self,
            text=text,
            fg_color=bubble_color,
            corner_radius=12,
            justify="left",
            wraplength=450,
            padx=15,
            pady=10,
            text_color="white"
        )

        bubble.pack(anchor=anchor, padx=15, pady=(2, 8))