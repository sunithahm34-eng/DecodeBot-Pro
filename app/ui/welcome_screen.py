import customtkinter as ctk
from app.ui.theme import *


class WelcomeScreen(ctk.CTkFrame):

    def __init__(self, parent, start_callback):

        super().__init__(
            parent,
            fg_color=CHAT_AREA
        )

        self.start_callback = start_callback

        self.create_widgets()

    def create_widgets(self):

        robot = ctk.CTkLabel(
            self,
            text="🤖",
            font=("Helvetica", 70)
        )
        robot.pack(pady=(90, 20))

        title = ctk.CTkLabel(
            self,
            text="Welcome to DecodeBot Pro",
            font=("Helvetica", 30, "bold"),
            text_color=TEXT
        )
        title.pack()

        subtitle = ctk.CTkLabel(
            self,
            text="Your Personal AI Assistant",
            font=("Helvetica", 16),
            text_color=TEXT_SECONDARY
        )
        subtitle.pack(pady=(10, 30))

        button = ctk.CTkButton(
            self,
            text="🚀 Start Chat",
            width=200,
            height=45,
            fg_color=PRIMARY,
            hover_color=SECONDARY,
            command=self.start_callback
        )

        button.pack()
        button.focus()
        button.bind("<Return>", lambda event: self.start_callback())