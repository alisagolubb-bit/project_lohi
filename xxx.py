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

        class MyBoxLayout(BoxLayout):
            def init(self, **kwargs):
                super().init(**kwargs)
                self.orientation = 'vertical'

                self.grid_layout = MyGridLayout()
                self.add_widget(self.grid_layout)

                self.result_label = Label(text="Ответ: ")
                self.add_widget(self.result_label)

                self.calc_button = Button(text="Вычислить")
                self.calc_button.bind(on_press=self.calculate)
                self.add_widget(self.calc_button)