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

        class MyApp(App):
            def build(self):
                return MyBoxLayout()

        if name == 'main':
            MyApp().run()