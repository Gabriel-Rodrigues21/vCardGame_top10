"""
model.py — Top What?
All game data and pure logic. Zero Kivy imports — fully testable standalone.
"""

import random

# ─── Theme catalogue ──────────────────────────────────────────────────────────
# Structure: { theme_label: [(card_display_name, internal_id), ...] }

THEMES: dict[str, list[tuple[str, str]]] = {
    "🎬 Cinema": [
        ("The Godfather",            "godfather"),
        ("Schindler's List",         "schindlers_list"),
        ("Pulp Fiction",             "pulp_fiction"),
        ("The Dark Knight",          "dark_knight"),
        ("Forrest Gump",             "forrest_gump"),
        ("Inception",                "inception"),
        ("The Shawshank Redemption", "shawshank"),
        ("Fight Club",               "fight_club"),
        ("Goodfellas",               "goodfellas"),
        ("The Matrix",               "matrix"),
    ],
    "🍕 Food": [
        ("Pizza Margherita",  "pizza"),
        ("Sushi",             "sushi"),
        ("Tacos",             "tacos"),
        ("Croissant",         "croissant"),
        ("Ramen",             "ramen"),
        ("Pasta Carbonara",   "carbonara"),
        ("Pad Thai",          "pad_thai"),
        ("Peking Duck",       "peking_duck"),
        ("Beef Wellington",   "beef_wellington"),
        ("Crème Brûlée",      "creme_brulee"),
    ],
    "🌍 History": [
        ("The Moon Landing",      "moon_landing"),
        ("French Revolution",     "french_revolution"),
        ("World War II",          "ww2"),
        ("The Renaissance",       "renaissance"),
        ("Industrial Revolution", "industrial"),
        ("Fall of Rome",          "fall_rome"),
        ("Black Death",           "black_death"),
        ("American Revolution",   "american_revolution"),
        ("The Cold War",          "cold_war"),
        ("The Printing Press",    "printing_press"),
    ],
    "🎵 Music": [
        ("Bohemian Rhapsody",      "bohemian"),
        ("Thriller",               "thriller"),
        ("Hotel California",       "hotel_california"),
        ("Smells Like Teen Spirit","nirvana"),
        ("Imagine",                "imagine"),
        ("Purple Rain",            "purple_rain"),
        ("Like a Rolling Stone",   "rolling_stone"),
        ("What's Going On",        "whats_going_on"),
        ("Respect",                "respect"),
        ("Johnny B. Goode",        "johnny"),
    ],
    "⚽ Sports": [
        ("1966 World Cup Final",      "world_cup_66"),
        ("Ali vs Frazier",            "ali_frazier"),
        ("Miracle on Ice",            "miracle_ice"),
        ("Michael Jordan's 6 rings",  "jordan"),
        ("Usain Bolt 9.58s",          "bolt"),
        ("Roger Federer Wimbledon",   "federer"),
        ("Lance Armstrong Tour",      "armstrong"),
        ("Jesse Owens Olympics",      "owens"),
        ("Super Bowl XLIX",           "super_bowl"),
        ("Nadia Comaneci 10.0",       "nadia"),
    ],
}

# Human-readable list title shown only to the host
TOP10_TITLES: dict[str, list[str]] = {
    "🎬 Cinema":  ["Top 10 Best Movies of All Time"],
    "🍕 Food":    ["Top 10 Most Iconic World Dishes"],
    "🌍 History": ["Top 10 Most Pivotal Historical Events"],
    "🎵 Music":   ["Top 10 Greatest Songs Ever Written"],
    "⚽ Sports":  ["Top 10 Most Legendary Sports Moments"],
}


# ─── GameState ────────────────────────────────────────────────────────────────

class GameState:
    """
    Holds all mutable state for one round of Top What?.
    No UI logic — only data and game rules.
    """

    TOTAL_CARDS = 10

    def __init__(self) -> None:
        self.theme_name: str = ""
        self.list_title: str = ""
        self._deck:      list[tuple[str, str]] = []   # shuffled full deck
        self._remaining: list[tuple[str, str]] = []   # cards not yet drawn
        self.current_card: tuple[str, str] | None = None
        # slots: position 1-10 → card display name (or None if empty)
        self.slots: dict[int, str | None] = {i: None for i in range(1, 11)}

    # ── Setup ─────────────────────────────────────────────────────────────

    def start(self, theme_name: str) -> None:
        """Initialise a fresh round for the given theme."""
        self.theme_name  = theme_name
        self.list_title  = self.select_top10(theme_name)
        self._deck       = list(THEMES[theme_name])
        random.shuffle(self._deck)
        self._remaining  = list(self._deck)
        self.current_card = None
        self.slots        = {i: None for i in range(1, 11)}

    # ── Queries ───────────────────────────────────────────────────────────

    @property
    def theme_names(self) -> list[str]:
        """All available theme labels."""
        return list(THEMES.keys())

    @property
    def cards_placed(self) -> int:
        return sum(1 for v in self.slots.values() if v is not None)

    @property
    def is_complete(self) -> bool:
        return self.cards_placed == self.TOTAL_CARDS

    @property
    def card_is_drawn(self) -> bool:
        return self.current_card is not None

    def slot_is_free(self, position: int) -> bool:
        return self.slots.get(position) is None

    # ── Actions ───────────────────────────────────────────────────────────

    def draw_card(self) -> tuple[str, str] | None:
        """
        Draw the next card from the deck.
        Returns the card tuple, or None if a card is already drawn / deck empty.
        """
        if self.card_is_drawn or not self._remaining:
            return None
        self.current_card = self._remaining.pop(0)
        return self.current_card

    def place_card(self, position: int) -> bool:
        """
        Place the currently drawn card at `position` (1-10).
        Returns True on success, False if illegal (slot taken, no card drawn, etc.)
        """
        if not self.card_is_drawn:
            return False
        if not self.slot_is_free(position):
            return False
        # current_card is guaranteed not None by the check above, but
        # guard and unpack to avoid "None is not subscriptable" errors
        card = self.current_card
        if card is None:
            return False
        display_name, _ = card
        self.slots[position] = display_name  # store display name
        self.current_card = None
        return True
    
    def select_top10(self, theme_name : str) -> str:
        """
        Select from the TOP10_TITLES an top10 list.
        """
        top_what = random.choice(TOP10_TITLES[theme_name])
        return top_what