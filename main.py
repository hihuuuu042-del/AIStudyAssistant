
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class StudyApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        layout.add_widget(Label(
            text="AI STUDY ASSISTANT",
            font_size=24
        ))

        self.question = TextInput(
            hint_text="Masukkan soal latihan..."
        )

        self.answer = Label(
            text="Selamat datang!"
        )

        send = Button(text="KIRIM")
        send.bind(on_press=self.reply)

        layout.add_widget(self.question)
        layout.add_widget(send)
        layout.add_widget(self.answer)

        return layout

    def reply(self, instance):
        q = self.question.text.strip()
        self.answer.text = (
            "Pertanyaan diterima:\n" + q
            if q else "Tulis pertanyaan dahulu."
        )

StudyApp().run()
