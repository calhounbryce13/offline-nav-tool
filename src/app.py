from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import Screen, ScreenManager, NoTransition





class Myapp(App):
    
    def build(self):
        Builder.load_file('design.kv')
        screenmanager = ScreenManager()
        screenmanager.transition = NoTransition()
        screenmanager.add_widget(mainscreen(name='home'))
        screenmanager.add_widget(addLocationScreen(name='addNew'))
        
        return screenmanager
    



class addLocationScreen(Screen):
    def __init__(self, **kwargs):
        super(addLocationScreen, self).__init__(**kwargs)


    def to_home(self):
        self.manager.current = "home"




class mainscreen(Screen):
    def __init__(self, **kwargs):
        super(mainscreen, self).__init__(**kwargs)



    def to_add_location(self):
        self.manager.current = 'addNew'





if __name__ == "__main__":
    Myapp().run()