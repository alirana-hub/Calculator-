from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class CalculatorApp(App):
    def build(self):
        main = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.display = TextInput(text="0", font_size=50, halign='right', readonly=True, multiline=False)
        main.add_widget(self.display)
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+'],
        ]
        for row in buttons:
            h = BoxLayout(spacing=10)
            for label in row:
                btn = Button(text=label, font_size=32, on_press=self.on_press)
                h.add_widget(btn)
            main.add_widget(h)
        return main

    def on_press(self, instance):
        text = instance.text
        if text == 'C':
            self.display.text = "0"
        elif text == '=':
            try:
                self.display.text = str(eval(self.display.text))
            except:
                self.display.text = "Error"
        else:
            if self.display.text == "0" or self.display.text == "Error":
                self.display.text = ""
            self.display.text += text

if __name__ == '__main__':
    CalculatorApp().run()