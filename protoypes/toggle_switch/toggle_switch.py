from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import Screen, ScreenManager








class Myapp(App):

    def build(self):
        Builder.load_file('toggle_switch.kv')
        screenmanager = ScreenManager()
        screenmanager.add_widget(mainscreen())
        
        return screenmanager




class mainscreen(Screen):
    def __init__(self, **kwargs):
        super(mainscreen, self).__init__(**kwargs)




if __name__ == "__main__":
    Myapp().run()
