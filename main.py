__version__ = "1.0.0"

import threading

from kivy.app import App
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from brain import EdithBrain
from voice import VoiceEngine


KV = r'''
#:import dp kivy.metrics.dp

<MessageBubble>:
    size_hint_y: None
    text_size: self.width - dp(28), None
    height: self.texture_size[1] + dp(24)
    padding: dp(14), dp(12)
    font_size: dp(30)
    color: 1, 1, 1, 1
    halign: 'left'
    valign: 'middle'

    canvas.before:
        Color:
            rgba: (0.62, 0.02, 0.02, 1) if root.sender == 'edith' else (0.09, 0.09, 0.09, 1)
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(16), dp(16), dp(16), dp(16)]

<RootLayout>:
    orientation: 'vertical'
    padding: dp(8)
    spacing: dp(7)

    canvas.before:
        Color:
            rgba: 0.015, 0.015, 0.015, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(68)

        Label:
            text: 'EDITH'
            font_size: dp(30)
            bold: True
            color: 0.9, 0.03, 0.03, 1

        Button:
            text: 'VOICE'
            size_hint_x: None
            width: dp(120)
            font_size: dp(20)
            background_normal: ''
            background_color: 0.62, 0.02, 0.02, 1
            on_release: root.listen()

    ScrollView:
        id: chat_scroll
        do_scroll_x: False

        BoxLayout:
            id: messages
            orientation: 'vertical'
            size_hint_y: None
            height: self.minimum_height
            spacing: dp(10)
            padding: dp(3)

    BoxLayout:
        size_hint_y: None
        height: dp(76)
        spacing: dp(6)

        TextInput:
            id: user_input
            multiline: False
            font_size: dp(30)
            foreground_color: 1, 1, 1, 1
            background_color: 0.08, 0.08, 0.08, 1
            cursor_color: 0.9, 0.03, 0.03, 1
            hint_text: 'Talk to Edith...'
            hint_text_color: 0.45, 0.45, 0.45, 1
            padding: dp(10), dp(10)
            on_text_validate: root.send_message()

        Button:
            text: 'SEND'
            size_hint_x: None
            width: dp(115)
            font_size: dp(20)
            background_normal: ''
            background_color: 0.62, 0.02, 0.02, 1
            on_release: root.send_message()
'''


class MessageBubble(Label):
    sender = StringProperty("user")


class RootLayout(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.brain = EdithBrain()
        self.voice = VoiceEngine()
        self.wake_enabled = True

    def on_kv_post(self, *_):
        Clock.schedule_once(self.startup, 0.3)

    def startup(self, *_):
        greeting = self.brain.startup_greeting()
        self.add_message(greeting, "edith")
        self.voice.speak(greeting)

        self.voice.start_wake_word(self.handle_voice)

    def add_message(self, text, sender):
        bubble = MessageBubble(
            text=str(text),
            sender=sender
        )

        bubble.bind(
            on_touch_down=self.copy_bubble
        )

        self.ids.messages.add_widget(bubble)

        Clock.schedule_once(
            lambda *_: setattr(
                self.ids.chat_scroll,
                "scroll_y",
                0
            ),
            0.05
        )

    def copy_bubble(self, widget, touch):
        if widget.collide_point(*touch.pos):
            Clipboard.copy(widget.text)
            return True
        return False

    def send_message(self):
        message = self.ids.user_input.text.strip()

        if not message:
            return

        self.ids.user_input.text = ""
        self.add_message(message, "user")

        self.process_async(message)

    def listen(self):
        self.voice.listen_once(self.handle_voice)

    def handle_voice(self, text):
        if not text:
            return

        Clock.schedule_once(
            lambda *_: self.receive_voice(text),
            0
        )

    def receive_voice(self, text):
        self.add_message(text, "user")
        self.process_async(text)

    def process_async(self, message):
        threading.Thread(
            target=self.process_message,
            args=(message,),
            daemon=True
        ).start()

    def process_message(self, message):
        reply = self.brain.respond(message)

        Clock.schedule_once(
            lambda *_: self.show_reply(reply),
            0
        )

    def show_reply(self, reply):
        self.add_message(reply, "edith")
        self.voice.speak(reply)


class EdithApp(App):

    def build(self):
        self.title = "Edith"
        Builder.load_string(KV)
        return RootLayout()


if __name__ == "__main__":
    EdithApp().run()
