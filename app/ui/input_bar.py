import customtkinter as ctk
from app.ui.theme import *


class InputBar(ctk.CTkFrame):

    def __init__(self, parent, send_callback):

        super().__init__(
            parent,
            height=70,
            fg_color=SIDEBAR
        )

        self.send_callback = send_callback

        self.pack_propagate(False)

        self.create_widgets()

    def create_widgets(self):

        self.message_box = ctk.CTkEntry(
            self,
            placeholder_text="😊 Ask anything...",
            height=40,
            font=("Helvetica", 14)
        )

        self.message_box.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(15, 10),
            pady=15
        )

        # Press Enter to Send
        self.message_box.bind("<Return>", self.send_message)

        self.attach_button = ctk.CTkButton(
            self,
            text="📎",
            width=40,
            state="disabled"
        )
        self.attach_button.pack(side="left", padx=5)

        self.voice_button = ctk.CTkButton(
            self,
            text="🎤",
            width=40,
            state="disabled"
        )
        self.voice_button.pack(side="left", padx=5)

        self.send_button = ctk.CTkButton(
            self,
            text="➜",
            width=50,
            fg_color=PRIMARY,
            command=self.send_message
        )

        self.send_button.pack(side="left", padx=(5, 15))

    def send_message(self, event=None):

        message = self.message_box.get().strip()

        if message:

            self.send_callback(message)

            self.message_box.delete(0, "end")
            self.message_box.focus()