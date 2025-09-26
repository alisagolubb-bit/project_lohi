from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import math


class MyGridLayout(GridLayout):
    def init(self, kwargs):
        super(MyGridLayout, self).__init__(**kwargs)
        self.cols = 2

        self.add_widget(Label(text="x= "))
        self.text_input_x = TextInput(multiline=False)
        self.add_widget(self.text_input_x)

        self.add_widget(Label(text="y= "))
        self.text_input_y = TextInput(multiline=False)
        self.add_widget(self.text_input_y)

        def calculate(self, instance):
        try:
            x = float(self.grid_layout.text_input_x.text)
            y = float(self.grid_layout.text_input_y.text)
            result = (
                    (abs(math.sin(2 * x))  2 - abs(math.cos(3 * y))  4) /
                    (math.pi  4 + 3.97)
                    +
                    (math.exp(-x * y) + 10 * x * y) /
                    (1.34 * y ** 4)
            )
            result = round(result, 2)
            self.result_label.text = f"Ответ: {result}"
        except ValueError:
            self.result_label.text = "Введите корректные числа"