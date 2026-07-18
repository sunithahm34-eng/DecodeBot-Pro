from datetime import datetime
from app.chatbot.rules import RULES


def get_response(message):

    message = message.lower().strip()

    # Dynamic Time
    if "time" in message:
        return f"🕒 Current Time: {datetime.now().strftime('%I:%M:%S %p')}"

    # Dynamic Date
    if "date" in message:
        return f"📅 Today's Date: {datetime.now().strftime('%d %B %Y')}"

    # Exact Match
    if message in RULES:
        return RULES[message]

    # Keyword Match
    for key in RULES:
        if key in message:
            return RULES[key]

    # Default Response
    return (
        "🤖 I'm still learning!\n\n"
        "Try asking:\n\n"
        "👋 hello\n"
        "🕒 time\n"
        "📅 date\n"
        "😂 joke\n"
        "🤓 fun fact\n"
        "❓ help"
    )