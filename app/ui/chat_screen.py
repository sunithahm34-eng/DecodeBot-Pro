import customtkinter as ctk

from app.ui.theme import *


class ChatScreen(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color=CHAT_AREA
        )

        self.create_widgets()

    def create_widgets(self):

        robot = ctk.CTkLabel(
            self,
            text="🤖",
            font=("Helvetica", 60)
        )
        robot.pack(pady=(80, 15))

        greeting = ctk.CTkLabel(
            self,
            text="Good Afternoon ☀️",
            font=("Helvetica", 28, "bold"),
            text_color=TEXT
        )
        greeting.pack()

        welcome = ctk.CTkLabel(
            self,
            text="Welcome to DecodeBot Pro",
            font=("Helvetica", 22),
            text_color=TEXT
        )
        welcome.pack(pady=(15, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Your Personal AI Assistant",
            font=("Helvetica", 16),
            text_color=TEXT_SECONDARY
        )
        subtitle.pack()

        start_button = ctk.CTkButton(
            self,
            text="🚀 Start Chat",
            width=180,
            height=45,
            fg_color=PRIMARY,
            hover_color=SECONDARY,
            font=("Helvetica", 15, "bold")
        )

        start_button.pack(pady=40)