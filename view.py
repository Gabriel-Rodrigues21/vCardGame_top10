"""
views.py — Top What?
All Kivy screens and reusable UI widgets.
Imports GameState from model.py for data; zero raw game-data defined here.
"""

from kivy.uix.screenmanager import Screen, SlideTransition, FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle, Rectangle
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.metrics import dp

from model import GameState

# ─── Palette ──────────────────────────────────────────────────────────────────
BG_COLOR     = (0.94, 0.94, 0.96, 1)
VIOLET_LIGHT = (0.72, 0.60, 0.92, 1)
VIOLET_DARK  = (0.55, 0.40, 0.80, 1)
VIOLET_SOFT  = (0.88, 0.82, 0.97, 1)
TEXT_DARK    = (0.18, 0.14, 0.28, 1)
TEXT_MID     = (0.45, 0.38, 0.60, 1)
WHITE        = (1, 1, 1, 1)
SLOT_EMPTY   = (0.86, 0.84, 0.94, 1)
SLOT_FILLED  = (0.70, 0.58, 0.90, 1)

Window.clearcolor = BG_COLOR


# ─── Reusable widgets ─────────────────────────────────────────────────────────

class VioletButton(Button):
    """Primary action button in the app's violet style."""

    def __init__(self, text="", icon="", radius=24, **kwargs):
        super().__init__(**kwargs)
        self.text = (icon + "  " if icon else "") + text
        self.background_normal = ""
        self.background_color  = VIOLET_LIGHT
        self.color    = TEXT_DARK
        self.bold     = True
        self.font_size = dp(16)
        self.size_hint_y = None
        self.height   = dp(52)
        self._radius  = radius
        with self.canvas.before:
            Color(*VIOLET_LIGHT)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size,
                                          radius=[dp(radius)])
        self.bind(pos=self._update_rect, size=self._update_rect,
                  on_press=self._on_press, on_release=self._on_release)

    def _update_rect(self, *_):
        self._rect.pos  = self.pos
        self._rect.size = self.size

    def _on_press(self, *_):
        self.background_color = VIOLET_DARK
        with self.canvas.before:
            Color(*VIOLET_DARK)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size,
                                          radius=[dp(self._radius)])

    def _on_release(self, *_):
        self.background_color = VIOLET_LIGHT
        with self.canvas.before:
            Color(*VIOLET_LIGHT)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size,
                                          radius=[dp(self._radius)])


class GhostButton(Button):
    """Transparent text-only back/nav button."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_color  = (0, 0, 0, 0)
        self.color     = TEXT_MID
        self.font_size = dp(15)
        self.size_hint_y = None
        self.height    = dp(40)


class SlotButton(Button):
    """One numbered ranking slot in the game list."""

    def __init__(self, slot_num: int, **kwargs):
        super().__init__(**kwargs)
        self.slot_num  = slot_num
        self.is_filled = False
        self.background_normal = ""
        self._apply_style()

    def _apply_style(self):
        c = SLOT_FILLED if self.is_filled else SLOT_EMPTY
        self.background_color = c
        self.color = WHITE if self.is_filled else TEXT_MID
        self.bold  = self.is_filled
        with self.canvas.before:
            Color(*c)
            self._rect = RoundedRectangle(pos=self.pos, size=self.size,
                                          radius=[dp(10)])
        self.bind(pos=lambda w, v: setattr(w._rect, 'pos', v),
                  size=lambda w, v: setattr(w._rect, 'size', v))

    def fill(self, card_name: str):
        self.is_filled = True
        self.text = f"#{self.slot_num}  {card_name}"
        self._apply_style()

    def reset_slot(self):
        self.is_filled = False
        self.text = f"#{self.slot_num}"
        self._apply_style()


def _rounded_box(color, radius=20) -> BoxLayout:
    """Return a BoxLayout with a rounded coloured background."""
    box = BoxLayout(orientation='vertical')
    with box.canvas.before:
        Color(*color)
        box._bg = RoundedRectangle(pos=box.pos, size=box.size, radius=[dp(radius)])
    box.bind(pos=lambda w, v: setattr(w._bg, 'pos', v),
             size=lambda w, v: setattr(w._bg, 'size', v))
    return box


# ─── Screen 1 — Home ──────────────────────────────────────────────────────────

class HomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = FloatLayout()

        with root.canvas.before:
            Color(*BG_COLOR)
            self._bg = Rectangle(pos=root.pos, size=root.size)
        root.bind(pos=lambda w, v: setattr(self._bg, 'pos', v),
                  size=lambda w, v: setattr(self._bg, 'size', v))

        # Soft decorative blobs
        with root.canvas.before:
            Color(0.80, 0.70, 0.95, 0.25)
            RoundedRectangle(pos=(Window.width * 0.55, Window.height * 0.65),
                             size=(dp(200), dp(200)), radius=[dp(100)])
            Color(0.70, 0.60, 0.90, 0.18)
            RoundedRectangle(pos=(-dp(60), -dp(60)),
                             size=(dp(220), dp(220)), radius=[dp(110)])

        col = BoxLayout(orientation='vertical', spacing=dp(24), padding=dp(40),
                        size_hint=(0.85, None), height=dp(320),
                        pos_hint={'center_x': 0.5, 'center_y': 0.5})

        col.add_widget(Label(text="[b]Top What?[/b]", markup=True,
                             font_size=dp(52), color=TEXT_DARK,
                             size_hint_y=None, height=dp(130), halign='center'))

        col.add_widget(Label(text="The ranking game for friends",
                             font_size=dp(15), color=TEXT_MID,
                             size_hint_y=None, height=dp(30), halign='center'))

        col.add_widget(Widget(size_hint_y=None, height=dp(10)))

        play_btn = VioletButton(text="Play", icon="▶", radius=28)
        play_btn.font_size = dp(20)
        play_btn.height    = dp(60)
        play_btn.bind(on_release=self._go_theme)
        col.add_widget(play_btn)

        root.add_widget(col)
        self.add_widget(root)

    def _go_theme(self, *_):
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current    = 'theme'


# ─── Screen 2 — Theme selection ───────────────────────────────────────────────

class ThemeScreen(Screen):

    def __init__(self, game: GameState, **kwargs):
        super().__init__(**kwargs)
        self._game = game
        self._theme_btns: dict[str, Button] = {}

        root = FloatLayout()
        with root.canvas.before:
            Color(*BG_COLOR)
            self._bg = Rectangle(pos=root.pos, size=root.size)
        root.bind(pos=lambda w, v: setattr(self._bg, 'pos', v),
                  size=lambda w, v: setattr(self._bg, 'size', v))

        col = BoxLayout(orientation='vertical', spacing=dp(14),
                        padding=[dp(28), dp(40)], size_hint=(1, 1))

        col.add_widget(Label(text="[b]Choose a Theme[/b]", markup=True,
                             font_size=dp(28), color=TEXT_DARK,
                             size_hint_y=None, height=dp(60), halign='center'))

        col.add_widget(Label(text="What will you rank today?",
                             font_size=dp(14), color=TEXT_MID,
                             size_hint_y=None, height=dp(24), halign='center'))

        col.add_widget(Widget(size_hint_y=None, height=dp(8)))

        for theme_name in self._game.theme_names:
            btn = Button(text=theme_name,
                         background_normal="", background_color=SLOT_EMPTY,
                         color=TEXT_DARK, font_size=dp(17), bold=True,
                         size_hint_y=None, height=dp(56))
            with btn.canvas.before:
                Color(*SLOT_EMPTY)
                btn._rect = RoundedRectangle(pos=btn.pos, size=btn.size,
                                             radius=[dp(14)])
            btn.bind(pos=lambda w, v: setattr(w._rect, 'pos', v),
                     size=lambda w, v: setattr(w._rect, 'size', v),
                     on_release=lambda b, n=theme_name: self._select(n, b))
            self._theme_btns[theme_name] = btn
            col.add_widget(btn)

        col.add_widget(Widget())  # push buttons to top

        self.next_btn = VioletButton(text="Next", icon="→")
        self.next_btn.opacity  = 0.4
        self.next_btn.disabled = True
        self.next_btn.bind(on_release=self._go_host)
        col.add_widget(self.next_btn)

        col.add_widget(GhostButton(text="← Back", on_release=self._go_back))

        root.add_widget(col)
        self.add_widget(root)

    def _select(self, name: str, btn: Button):
        for n, b in self._theme_btns.items():
            c = VIOLET_LIGHT if n == name else SLOT_EMPTY
            b.background_color = c
            with b.canvas.before:
                Color(*c)
                b._rect = RoundedRectangle(pos=b.pos, size=b.size, radius=[dp(14)])
        self._game.theme_name = name          # store selection in model
        self.next_btn.opacity  = 1.0
        self.next_btn.disabled = False

    def _go_host(self, *_):
        host_screen = self.manager.get_screen('host')
        host_screen.refresh()
        self.manager.transition = SlideTransition(direction='left')
        self.manager.current    = 'host'

    def _go_back(self, *_):
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current    = 'home'


# ─── Screen 3 — Host + reveal ─────────────────────────────────────────────────

class HostScreen(Screen):
    """
    Two sub-states:
      • PICK  — host hasn't tapped "Reveal Theme" yet  (theme is secret)
      • READY — theme revealed, "Start Game" shown
    """

    def __init__(self, game: GameState, **kwargs):
        super().__init__(**kwargs)
        self._game = game

        root = FloatLayout()
        with root.canvas.before:
            Color(*BG_COLOR)
            self._bg = Rectangle(pos=root.pos, size=root.size)
        root.bind(pos=lambda w, v: setattr(self._bg, 'pos', v),
                  size=lambda w, v: setattr(self._bg, 'size', v))

        # ── shared column ──
        self._col = BoxLayout(orientation='vertical', spacing=dp(20),
                              padding=dp(36), size_hint=(0.9, None),
                              height=dp(520),
                              pos_hint={'center_x': 0.5, 'center_y': 0.5})

        self._icon_lbl = Label(text="👑", font_size=dp(64),
                               size_hint_y=None, height=dp(80))
        self._col.add_widget(self._icon_lbl)

        self._title_lbl = Label(text="[b]Pick the Host[/b]", markup=True,
                                font_size=dp(28), color=TEXT_DARK,
                                size_hint_y=None, height=dp(50), halign='center')
        self._col.add_widget(self._title_lbl)

        self._sub_lbl = Label(
            text="Pass the phone to the chosen player.\nOnly they will see the Top 10 list.",
            font_size=dp(14), color=TEXT_MID, halign='center',
            size_hint_y=None, height=dp(60))
        self._col.add_widget(self._sub_lbl)

        # ── theme reveal card (hidden initially) ──
        self._reveal_card = _rounded_box(VIOLET_SOFT, radius=18)
        self._reveal_card.size_hint_y = None
        self._reveal_card.height      = dp(90)
        self._reveal_card.opacity     = 0
        self._reveal_card.padding     = [dp(16), dp(12)]
        self._reveal_card.spacing     = dp(4)

        self._theme_name_lbl = Label(text="", font_size=dp(22), bold=True,
                                     color=TEXT_DARK, halign='center')
        self._theme_name_lbl.bind(
            size=lambda w, _: setattr(w, 'text_size', (w.width, None)))
        self._reveal_card.add_widget(
            Label(text="Your theme is:", font_size=dp(12), color=TEXT_MID,
                  size_hint_y=None, height=dp(20), halign='center'))
        self._reveal_card.add_widget(self._theme_name_lbl)
        self._col.add_widget(self._reveal_card)

        self._col.add_widget(Widget(size_hint_y=None, height=dp(6)))

        # ── primary action button (changes between states) ──
        self._action_btn = VioletButton(text="Reveal Theme", icon="🎲")
        self._action_btn.font_size = dp(18)
        self._action_btn.height    = dp(60)
        self._action_btn.bind(on_release=self._on_action)
        self._col.add_widget(self._action_btn)

        self._col.add_widget(
            GhostButton(text="↩ Return", on_release=self._go_back))

        root.add_widget(self._col)
        self.add_widget(root)

        self._state = 'pick'

    # ── public ────────────────────────────────────────────────────────────

    def refresh(self):
        """Called by ThemeScreen before navigating here — reset to PICK state."""
        self._state = 'pick'
        self._title_lbl.text      = "[b]Pick the Host[/b]"
        self._sub_lbl.text        = ("Pass the phone to the chosen player.\n"
                                     "Only they will see the Top 10 list.")
        self._action_btn.text     = "🎲  Reveal Theme"
        self._reveal_card.opacity = 0

    # ── private ───────────────────────────────────────────────────────────

    def _on_action(self, *_):
        if self._state == 'pick':
            self._show_theme()
        else:
            self._start_game()

    def _show_theme(self):
        """Transition from PICK → READY: reveal the theme to the host."""
        self._state = 'ready'
        self._theme_name_lbl.text = self._game.theme_name

        # Animate the reveal card in
        self._reveal_card.opacity = 0
        anim = Animation(opacity=1, duration=0.35)
        anim.start(self._reveal_card)

        # Update surrounding copy and button
        self._title_lbl.text  = "[b]Ready, Host?[/b]"
        self._sub_lbl.text    = ("Memorise the list title above.\n"
                                 "Don't show it to the other players!")
        self._action_btn.text = "▶  Start Game"

    def _start_game(self):
        self._game.start(self._game.theme_name)
        game_screen = self.manager.get_screen('game')
        game_screen.setup_ui()
        self.manager.transition = FadeTransition(duration=0.4)
        self.manager.current    = 'game'

    def _go_back(self, *_):
        self.manager.transition = SlideTransition(direction='right')
        self.manager.current    = 'theme'


# ─── Screen 4 — Game ──────────────────────────────────────────────────────────

class GameScreen(Screen):

    def __init__(self, game: GameState, **kwargs):
        super().__init__(**kwargs)
        self._game    = game
        self._slots: dict[int, SlotButton] = {}

        self._root = FloatLayout()
        with self._root.canvas.before:
            Color(*BG_COLOR)
            self._bg = Rectangle(pos=self._root.pos, size=self._root.size)
        self._root.bind(pos=lambda w, v: setattr(self._bg, 'pos', v),
                        size=lambda w, v: setattr(self._bg, 'size', v))

        # ── Main list column ──
        self._main_col = BoxLayout(orientation='vertical', spacing=dp(6),
                                   padding=[dp(20), dp(16)], size_hint=(1, 1))

        header = BoxLayout(orientation='horizontal',
                           size_hint_y=None, height=dp(50))
        self._title_lbl = Label(text="", font_size=dp(14), color=TEXT_MID,
                                halign='left', valign='middle')
        self._title_lbl.bind(
            size=lambda w, _: setattr(w, 'text_size', w.size))
        self._count_lbl = Label(text="", font_size=dp(13), color=VIOLET_DARK,
                                halign='right', valign='middle',
                                size_hint_x=0.3)
        self._count_lbl.bind(
            size=lambda w, _: setattr(w, 'text_size', w.size))
        header.add_widget(self._title_lbl)
        header.add_widget(self._count_lbl)
        self._main_col.add_widget(header)

        scroll = ScrollView(size_hint=(1, 1))
        self._slots_grid = GridLayout(cols=1, spacing=dp(6),
                                      size_hint_y=None, padding=[0, dp(4)])
        self._slots_grid.bind(
            minimum_height=self._slots_grid.setter('height'))
        scroll.add_widget(self._slots_grid)
        self._main_col.add_widget(scroll)

        self._draw_btn = VioletButton(text="Draw a Card", icon="🃏")
        self._draw_btn.height    = dp(58)
        self._draw_btn.font_size = dp(17)
        self._draw_btn.bind(on_release=self._draw_card)
        self._main_col.add_widget(self._draw_btn)

        self._root.add_widget(self._main_col)

        # ── Card overlay ──
        self._card_overlay = FloatLayout(size_hint=(1, 1), opacity=0,
                                         disabled=True)
        with self._card_overlay.canvas.before:
            Color(0.1, 0.08, 0.18, 0.55)
            self._dim = Rectangle(pos=self._card_overlay.pos,
                                  size=self._card_overlay.size)
        self._card_overlay.bind(
            pos=lambda w, v: setattr(self._dim, 'pos', v),
            size=lambda w, v: setattr(self._dim, 'size', v))

        card_box = BoxLayout(orientation='vertical', spacing=dp(16),
                             padding=dp(30), size_hint=(0.82, None),
                             height=dp(260),
                             pos_hint={'center_x': 0.5, 'center_y': 0.55})
        with card_box.canvas.before:
            Color(*VIOLET_SOFT)
            self._card_bg = RoundedRectangle(pos=card_box.pos,
                                             size=card_box.size,
                                             radius=[dp(24)])
        card_box.bind(pos=lambda w, v: setattr(self._card_bg, 'pos', v),
                      size=lambda w, v: setattr(self._card_bg, 'size', v))

        card_box.add_widget(
            Label(text="✨  Card drawn!", font_size=dp(13), color=TEXT_MID,
                  size_hint_y=None, height=dp(24), halign='center'))

        self._card_lbl = Label(text="", font_size=dp(22), color=TEXT_DARK,
                               bold=True, halign='center', size_hint_y=1)
        self._card_lbl.bind(
            size=lambda w, _: setattr(w, 'text_size', (w.width, None)))
        card_box.add_widget(self._card_lbl)

        card_box.add_widget(
            Label(text="Tap anywhere to return\nand choose a position",
                  font_size=dp(13), color=TEXT_MID, halign='center',
                  size_hint_y=None, height=dp(40)))

        self._card_overlay.add_widget(card_box)
        self._card_overlay.bind(on_touch_down=self._hide_card)
        self._root.add_widget(self._card_overlay)

        # ── Win overlay ──
        self._win_overlay = FloatLayout(size_hint=(1, 1), opacity=0,
                                        disabled=True)
        with self._win_overlay.canvas.before:
            Color(0.1, 0.08, 0.18, 0.70)
            self._win_dim = Rectangle(pos=self._win_overlay.pos,
                                      size=self._win_overlay.size)
        self._win_overlay.bind(
            pos=lambda w, v: setattr(self._win_dim, 'pos', v),
            size=lambda w, v: setattr(self._win_dim, 'size', v))

        win_box = BoxLayout(orientation='vertical', spacing=dp(18),
                            padding=dp(32), size_hint=(0.88, None),
                            height=dp(340),
                            pos_hint={'center_x': 0.5, 'center_y': 0.52})
        with win_box.canvas.before:
            Color(*WHITE)
            self._win_bg = RoundedRectangle(pos=win_box.pos, size=win_box.size,
                                            radius=[dp(24)])
        win_box.bind(pos=lambda w, v: setattr(self._win_bg, 'pos', v),
                     size=lambda w, v: setattr(self._win_bg, 'size', v))

        win_box.add_widget(Label(text="🏆", font_size=dp(52),
                                 size_hint_y=None, height=dp(70)))
        win_box.add_widget(Label(text="[b]Round Complete![/b]", markup=True,
                                 font_size=dp(26), color=TEXT_DARK,
                                 size_hint_y=None, height=dp(40)))

        self._win_msg = Label(text="", font_size=dp(13), color=TEXT_MID,
                              halign='center', size_hint_y=None, height=dp(36))
        self._win_msg.bind(
            size=lambda w, _: setattr(w, 'text_size', (w.width, None)))
        win_box.add_widget(self._win_msg)

        again_btn = VioletButton(text="Play Again", icon="🔄")
        again_btn.bind(on_release=self._play_again)
        win_box.add_widget(again_btn)

        win_box.add_widget(
            GhostButton(text="🏠  Home", on_release=self._go_home))

        self._win_overlay.add_widget(win_box)
        self._root.add_widget(self._win_overlay)

        self.add_widget(self._root)

    # ── Called by HostScreen before navigating here ────────────────────────

    def setup_ui(self):
        """Rebuild the slot list from the freshly started GameState."""
        self._title_lbl.text = self._game.list_title
        self._count_lbl.text = f"0 / {GameState.TOTAL_CARDS}"

        self._win_overlay.opacity  = 0
        self._win_overlay.disabled = True
        self._card_overlay.opacity = 0
        self._card_overlay.disabled = True

        self._slots_grid.clear_widgets()
        self._slots.clear()
        for i in range(1, GameState.TOTAL_CARDS + 1):
            btn = SlotButton(slot_num=i, text=f"#{i}",
                             size_hint_y=None, height=dp(50))
            btn.bind(on_release=lambda b=btn: self._place_card(b))
            self._slots[i] = btn
            self._slots_grid.add_widget(btn)

        self._draw_btn.disabled = False
        self._draw_btn.opacity  = 1.0
        self._draw_btn.text     = "🃏  Draw a Card"

    # ── Game actions ───────────────────────────────────────────────────────

    def _draw_card(self, *_):
        card = self._game.draw_card()
        if card is None:
            return
        self._card_lbl.text = card[0]
        self._draw_btn.disabled = True
        self._draw_btn.opacity  = 0.4
        self._card_overlay.disabled = False
        Animation(opacity=1, duration=0.25).start(self._card_overlay)

    def _hide_card(self, widget, touch):
        if not self._game.card_is_drawn:
            return False
        anim = Animation(opacity=0, duration=0.2)
        anim.bind(on_complete=lambda *_:
                  setattr(self._card_overlay, 'disabled', True))
        anim.start(self._card_overlay)
        return True

    def _place_card(self, slot_btn: SlotButton):
        if self._card_overlay.opacity > 0:
            return   # dismiss card overlay first
        if self._game.place_card(slot_btn.slot_num):
            slot_btn.fill(self._game.slots[slot_btn.slot_num])
            self._count_lbl.text = (f"{self._game.cards_placed} "
                                    f"/ {GameState.TOTAL_CARDS}")
            if self._game.is_complete:
                self._show_win()
            else:
                self._draw_btn.disabled = False
                self._draw_btn.opacity  = 1.0

    def _show_win(self):
        self._win_msg.text = (f"All 10 cards placed!\n"
                              f"Theme: {self._game.theme_name}")
        self._win_overlay.disabled = False
        Animation(opacity=1, duration=0.35).start(self._win_overlay)

    def _play_again(self, *_):
        self._game.start(self._game.theme_name)
        anim = Animation(opacity=0, duration=0.25)
        anim.bind(on_complete=lambda *_: self.setup_ui())
        anim.start(self._win_overlay)

    def _go_home(self, *_):
        self.manager.transition = FadeTransition(duration=0.4)
        self.manager.current    = 'home'