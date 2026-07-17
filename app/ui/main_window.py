import customtkinter as ctk
from app.ui.sidebar import Sidebar
from app.ui.chat_screen import ChatScreen
from app.ui.theme import *

class MainWindow:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.app = ctk.CTk()

        self.app.title("🤖 DecodeBot Pro")

        self.app.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self.app.configure(
            fg_color=BACKGROUND
        )
        self.sidebar = Sidebar(self.app)

        self.sidebar.pack(
            side="left",
            fill="y"
        )
        self.chat_screen = ChatScreen(self.app)

        self.chat_screen.pack(
            side="left",
            fill="both",
            expand=True
        )
    def run(self):

        self.app.mainloop()