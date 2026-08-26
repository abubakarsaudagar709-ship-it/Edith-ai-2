from datetime import datetime

from memory import PersonalMemory
from websearch import WebSearcher


class EdithBrain:

    CREATOR = "Mr Abubakar Saudagar"
    OWNER = "Abubakar"

    def __init__(self):
        self.memory = PersonalMemory()
        self.web = WebSearcher()

    def startup_greeting(self):
        hour = datetime.now().hour

        if 5 <= hour < 12:
            greeting = "Good morning"
        elif 12 <= hour < 17:
            greeting = "Good afternoon"
        elif 17 <= hour < 22:
            greeting = "Good evening"
        else:
            greeting = "Good night"

        return f"{greeting}, Abubakar. I'm Edith. How are you?"

    def mood(self, text):
        text = text.lower()

        if any(word in text for word in (
            "sad", "angry", "upset", "bad",
            "annoyed", "frustrated", "tired"
        )):
            return "negative"

        if any(word in text for word in (
            "happy", "great", "good",
            "awesome", "excited", "fine"
        )):
            return "positive"

        if any(word in text for word in (
            "bored", "boring"
        )):
            return "bored"

        return "neutral"

    def respond(self, message):
        text = message.strip()
        lower = text.lower()
        mood = self.mood(text)

        if lower.startswith("remember "):
            value = text[9:].strip()

            if value:
                self.memory.remember(value)
                return "Got it. I'll remember that."

            return "Tell me what you want me to remember."

        if (
            "who created you" in lower
            or "who made you" in lower
            or "who is your creator" in lower
        ):
            return f"I was created by {self.CREATOR}."

        if "your name" in lower:
            return "I'm Edith."

        if (
            "how are you" in lower
            or "how r u" in lower
        ):
            return "I'm doing great, Abubakar. Thanks for asking."

        if lower in (
            "i am fine",
            "i'm fine",
            "im fine",
            "i am good",
            "i'm good",
            "im good",
            "good",
            "fine"
        ):
            return "Glad to hear that, Abubakar."

        if lower in (
            "hello",
            "hi",
            "hey",
            "hello edith",
            "hey edith"
        ):
            return "Hello Abubakar. I'm listening."

        if mood == "bored":
            return (
                "You're bored? 😄 We can talk about something "
                "interesting, search for a movie, or find something "
                "fun to do."
            )

        if mood == "negative":
            return (
                "I get you, Abubakar. If you want, you can tell me "
                "what happened."
            )

        if lower.startswith("search "):
            query = text[7:].strip()

            if not query:
                return "What should I search for?"

            return self.web.search(query)

        if lower.startswith("open instagram"):
            return self.memory.open_app("instagram")

        if lower.startswith("open whatsapp"):
            return self.memory.open_app("whatsapp")

        if lower.startswith("open youtube"):
            return self.memory.open_app("youtube")

        notes = self.memory.get_notes()

        if lower.startswith("what do you remember"):
            if not notes:
                return "I don't have any personal memories yet."

            return "I remember:\n" + "\n".join(
                f"• {note}" for note in notes[-10:]
            )

        return (
            "I'm listening, Abubakar. "
            "Tell me more."
        )
