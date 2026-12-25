from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
import time

class MiApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        self.label = Label(text='Capturar pantalla', font_size=30)
        boton = Button(text='CAPTURAR', font_size=30)
        boton.bind(on_press=self.capturar)
        layout.add_widget(self.label)
        layout.add_widget(boton)
        return layout

    def capturar(self, instance):
        nombre = f"captura_{int(time.time())}.png"
        Window.screenshot(name=nombre)
        self.label.text = f'Guardada: {nombre}'

MiApp().run()
