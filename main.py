"""
main.py — Top What?
Entry point only. Wires the GameState model to the Kivy screens and launches.

Run:   python main.py
Build: buildozer android debug
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

from model import GameState
from view import HomeScreen, ThemeScreen, HostScreen, GameScreen, BG_COLOR


class TopWhatApp(App):

    def build(self):
        Window.clearcolor = BG_COLOR

        # One shared game-state instance flows through all screens
        game = GameState()

        sm = ScreenManager()
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(ThemeScreen(game=game, name='theme'))
        sm.add_widget(HostScreen(game=game,  name='host'))
        sm.add_widget(GameScreen(game=game,  name='game'))
        return sm


if __name__ == '__main__':
    TopWhatApp().run()