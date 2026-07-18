import customtkinter as ctk

from app.ui.header import Header
from app.ui.theme import *
from app.ui.input_bar import InputBar
from app.ui.chat_container import ChatContainer
from app.ui.message_bubble import MessageBubble
from app.ui.welcome_screen import WelcomeScreen

from app.chatbot.engine import get_response


class ChatScreen(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color=CHAT_AREA)

        # Header
        self.header = Header(self)
        self.header.pack(fill="x")

        # Main content
        self.content = ctk.CTkFrame(
            self,
            fg_color=CHAT_AREA
        )
        self.content.pack(fill="both", expand=True)

        # Welcome Screen
        self.welcome_screen = WelcomeScreen(
            self.content,
            self.start_chat
        )
        self.welcome_screen.pack(fill="both", expand=True)

        # Chat container (hidden initially)
        self.chat_container = None

        # Input bar (hidden initially)
        self.input_bar = InputBar(
            self,
            self.handle_message
        )

    def start_chat(self):

        # Remove welcome screen
        self.welcome_screen.destroy()

        # Show chat
        self.chat_container = ChatContainer(self.content)
        self.chat_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # Show input bar
        self.input_bar.pack(
            fill="x",
            side="bottom"
        )

        # First bot message
        self.handle_bot_message(
            "👋 Welcome to DecodeBot Pro!\n\n"
            "How can I help you today?"
        )

        self.input_bar.message_box.focus()

    def handle_message(self, message):

        if self.chat_container is None:
            return

        user = MessageBubble(
            self.chat_container,
            message,
            "user"
        )
        self.chat_container.add_message(user)

        response = get_response(message)

        self.handle_bot_message(response)

    def handle_bot_message(self, message):

        bot = MessageBubble(
            self.chat_container,
            message,
            "bot"
        )

        self.chat_container.add_message(bot)