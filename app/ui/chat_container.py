import customtkinter as ctk
from app.ui.theme import *


class ChatContainer(ctk.CTkScrollableFrame):

    def __init__(self, parent):
        super().__init__(
            parent,
            fg_color=CHAT_AREA
        )

    def add_message(self, bubble):

        bubble.pack(
            fill="x",
            pady=5,
            padx=5
        )

        self.update_idletasks()

        self._parent_canvas.yview_moveto(1.0)