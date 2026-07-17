import customtkinter as ctk

from app.ui.theme import *


class Sidebar(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            width=SIDEBAR_WIDTH,
            fg_color=SIDEBAR
        )

        self.pack_propagate(False)

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="🤖 DecodeBot Pro",
            font=("Helvetica", 20, "bold"),
            text_color=TEXT
        )

        title.pack(pady=(25,40))

        menu_items = [
            "🏠 Home",
            "💬 Chat",
            "📊 Dashboard",
            "📜 History",
            "⭐ Favorites",
            "⚙️ Settings",
            "ℹ️ About"
        ]

        for item in menu_items:

            button = ctk.CTkButton(
                self,
                text=item,
                fg_color="transparent",
                hover_color=PRIMARY,
                anchor="w",
                height=45,
                font=("Helvetica",15)
            )

            button.pack(fill="x", padx=15, pady=5)

        title.pack(pady=25)