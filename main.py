from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock


KV = r'''
#:import dp kivy.metrics.dp

<MessageBubble>:
    size_hint_y: None
    height: self.texture_size[1] + dp(24)
    text_size: self.width - dp(24), None
    padding: dp(12), dp(12)
    font_size: dp(30)
    color: 1, 1, 1, 1
    halign: 'left'
    valign: 'middle'
    canvas.before:
        Color:
            rgba: (0.65, 0.02, 0.02, 1) if root.sender == 'edith' else (0.08, 0.08, 0.08, 1)
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(14), dp(14), dp(14), dp(14)]

<RootLayout>:
    orientation: 'vertical'
    spacing: dp(6)
    padding: dp(8)
    canvas.before:
        Color:
            rgba: 0.015, 0.015, 0.015, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(70)
        padding: dp(10)

        Label:
            text: 'EDITH'
            font_size: dp(30)
            bold: True
            color: 0.9, 0.05, 0.05, 1

    ScrollView:
        id: chat_scroll
        do_scroll_x: False

        BoxLayout:
            id: messages
            orientation: 'vertical'
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(10)
            padding: dp(4)

    BoxLayout:
        size_hint_y: None
        height: dp(70)
        spacing: dp(6)

        TextInput:
            id: user_input
            multiline: False
            font_size: dp(30)
            foreground_color: 1, 1, 1, 1
            background_color: 0.08, 0.08, 0.08, 1
            cursor_color: 0.9, 0.05, 0.05, 1
            hint_text: 'Talk to Edith...'
            hint_text_color: 0.5, 0.5, 0.5, 1
            padding: dp(10), dp(10)
            on_text_validate: root.send_message()

        Button:
            text: 'SEND'
            size_hint_x: None
            width: dp(110)
            font_size: dp(22)
            background_normal: ''
            background_color: 0.65, 0.02, 0.02, 1
            on_release: root.send_message()
'''


class MessageBubble(Label):
    sender = StringProperty('user')


class RootLayout(BoxLayout):

    def on_kv_post(self, base_widget):
        Clock.schedule_once(self.startup, 0.2)

    def startup(self, *_):
        self.add_message(
            "Good morning, Abubakar. I'm Edith. How are you?",
            "edith"
        )

    def add_message(self, text, sender):
        bubble = MessageBubble(
            text=text,
            sender=sender
        )
        self.ids.messages.add_widget(bubble)

        Clock.schedule_once(
            lambda *_: setattr(
                self.ids.chat_scroll,
                'scroll_y',
                0
            ),
            0.05
        )

    def send_message(self):
        message = self.ids.user_input.text.strip()

        if not message:
            return

        self.add_message(message, "user")
        self.ids.user_input.text = ""

        reply = self.basic_reply(message)

        Clock.schedule_once(
            lambda *_: self.add_message(reply, "edith"),
            0.25
        )

    def basic_reply(self, message):
        text = message.lower()

        if "who created you" in text or "who made you" in text:
            return "I was created by Mr Abubakar Saudagar."

        if "how are you" in text:
            return "I'm doing great, Abubakar. Glad you asked."

        if text in ("i am fine", "i'm fine", "i am good", "i'm good", "good"):
            return "Glad to hear that, Abubakar."

        if "hello" in text or "hi" in text:
            return "Hello Abubakar! I'm Edith."

        return "I'm listening, Abubakar."


class EdithApp(App):

    def build(self):
        self.title = "Edith"
        Builder.load_string(KV)
        return RootLayout()


if __name__ == "__main__":
    EdithApp().run()
