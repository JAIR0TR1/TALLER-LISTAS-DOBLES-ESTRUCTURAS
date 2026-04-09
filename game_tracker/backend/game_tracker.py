"""
game_tracker.py
GameTracker Service — Business Logic Layer.
Manages the game match history using a DoublyLinkedList.
"""

from backend.doubly_linked_list import DoublyLinkedList


class GameTracker:
    """
    Service class that encapsulates all game match history operations.
    Core data structure: DoublyLinkedList.
    Each match record is a node in the list.
    """

    # Pre-loaded match history (seed data)
    SEED_MATCHES = [
        {
            "id": 1, "game": "Counter-Strike 2", "mode": "Competitivo",
            "result": "Victoria", "score": "16 - 10", "kills": 28, "deaths": 14,
            "assists": 7, "duration": "42 min", "map": "Dust II",
            "date": "2026-04-01", "rating": 4, "icon": "🎯",
            "badge_color": "#00e676"
        },
        {
            "id": 2, "game": "Valorant", "mode": "Clasificatoria",
            "result": "Derrota", "score": "11 - 13", "kills": 18, "deaths": 22,
            "assists": 5, "duration": "55 min", "map": "Ascent",
            "date": "2026-04-02", "rating": 2, "icon": "🔫",
            "badge_color": "#ff1744"
        },
        {
            "id": 3, "game": "League of Legends", "mode": "Normal",
            "result": "Victoria", "score": "35 - 20", "kills": 9, "deaths": 3,
            "assists": 14, "duration": "38 min", "map": "Summoner's Rift",
            "date": "2026-04-03", "rating": 5, "icon": "⚔️",
            "badge_color": "#00e676"
        },
        {
            "id": 4, "game": "Apex Legends", "mode": "Battle Royale",
            "result": "Top 3", "score": "—", "kills": 6, "deaths": 1,
            "assists": 4, "duration": "28 min", "map": "King's Canyon",
            "date": "2026-04-04", "rating": 4, "icon": "🚀",
            "badge_color": "#ff9100"
        },
        {
            "id": 5, "game": "Fortnite", "mode": "Duos",
            "result": "Victoria Regia", "score": "—", "kills": 11, "deaths": 0,
            "assists": 3, "duration": "22 min", "map": "Battle Island",
            "date": "2026-04-05", "rating": 5, "icon": "🏆",
            "badge_color": "#00e676"
        },
        {
            "id": 6, "game": "Counter-Strike 2", "mode": "Competitivo",
            "result": "Derrota", "score": "12 - 16", "kills": 20, "deaths": 19,
            "assists": 6, "duration": "48 min", "map": "Mirage",
            "date": "2026-04-06", "rating": 3, "icon": "🎯",
            "badge_color": "#ff1744"
        },
        {
            "id": 7, "game": "Valorant", "mode": "No clasificatoria",
            "result": "Victoria", "score": "13 - 7", "kills": 22, "deaths": 11,
            "assists": 9, "duration": "35 min", "map": "Haven",
            "date": "2026-04-07", "rating": 4, "icon": "🔫",
            "badge_color": "#00e676"
        },
        {
            "id": 8, "game": "League of Legends", "mode": "Clasificatoria",
            "result": "Derrota", "score": "22 - 34", "kills": 4, "deaths": 7,
            "assists": 11, "duration": "44 min", "map": "Summoner's Rift",
            "date": "2026-04-08", "rating": 2, "icon": "⚔️",
            "badge_color": "#ff1744"
        },
    ]

    _next_id = 9   # Auto-increment ID counter

    def __init__(self):
        self.history = DoublyLinkedList()
        self._load_seed_data()

    # ─────────────────────────────────────────────
    # SEED
    # ─────────────────────────────────────────────
    def _load_seed_data(self) -> None:
        """Populate the doubly linked list with initial match history."""
        for match in self.SEED_MATCHES:
            self.history.append(match)

    # ─────────────────────────────────────────────
    # ADD operations
    # ─────────────────────────────────────────────
    def _build_match(self, data: dict) -> dict:
        """Build a match record dict from raw input data."""
        result = data.get("result", "Victoria")
        color_map = {
            "Victoria": "#00e676", "Victoria Regia": "#00e676",
            "Top 3": "#ff9100", "Derrota": "#ff1744", "Empate": "#ffeb3b"
        }
        match = {
            "id": GameTracker._next_id,
            "game":     data.get("game", "Unknown"),
            "mode":     data.get("mode", "Normal"),
            "result":   result,
            "score":    data.get("score", "—"),
            "kills":    int(data.get("kills", 0)),
            "deaths":   int(data.get("deaths", 0)),
            "assists":  int(data.get("assists", 0)),
            "duration": data.get("duration", "0 min"),
            "map":      data.get("map", "Unknown"),
            "date":     data.get("date", "2026-04-09"),
            "rating":   int(data.get("rating", 3)),
            "icon":     data.get("icon", "🎮"),
            "badge_color": color_map.get(result, "#9c27b0"),
        }
        GameTracker._next_id += 1
        return match

    def add_match(self, data: dict) -> dict:
        """Append a new match at the end of the history list."""
        match = self._build_match(data)
        self.history.append(match)
        return match

    def prepend_match(self, data: dict) -> dict:
        """Prepend a new match at the beginning of the history list."""
        match = self._build_match(data)
        self.history.prepend(match)
        return match

    def insert_match(self, index: int, data: dict) -> dict:
        """Insert a new match at a specific position."""
        match = self._build_match(data)
        self.history.insert(index, match)
        return match

    def remove_match(self, index: int) -> dict:
        """Remove the match at the given index."""
        return self.history.remove(index)

    # ─────────────────────────────────────────────
    # NAVIGATION  (key DLL advantage)
    # ─────────────────────────────────────────────
    def next_match(self) -> dict:
        return self.history.go_next()

    def prev_match(self) -> dict:
        return self.history.go_prev()

    def view_match(self, index: int) -> dict:
        return self.history.jump_to(index)

    # ─────────────────────────────────────────────
    # QUERY
    # ─────────────────────────────────────────────
    def get_all(self) -> list:
        return self.history.get_all()

    def get_current(self) -> dict:
        return self.history.get_current()

    def get_current_index(self) -> int:
        return self.history.get_current_index()

    def get_total(self) -> int:
        return self.history.length

    def search(self, query: str) -> int:
        return self.history.search_by_game(query)

    # ─────────────────────────────────────────────
    # STATS  (computed from the DLL traversal)
    # ─────────────────────────────────────────────
    def get_stats(self) -> dict:
        """Compute aggregate stats by traversing the full list."""
        matches = self.get_all()
        if not matches:
            return {}
        total    = len(matches)
        wins     = sum(1 for m in matches if m["result"] in ("Victoria", "Victoria Regia"))
        losses   = sum(1 for m in matches if m["result"] == "Derrota")
        kills    = sum(m["kills"] for m in matches)
        deaths   = sum(m["deaths"] for m in matches)
        kd_ratio = round(kills / deaths, 2) if deaths > 0 else kills
        return {
            "total": total,
            "wins": wins,
            "losses": losses,
            "win_rate": round((wins / total) * 100, 1),
            "total_kills": kills,
            "total_deaths": deaths,
            "kd_ratio": kd_ratio,
        }

    # ─────────────────────────────────────────────
    # FULL STATE  (sent to frontend)
    # ─────────────────────────────────────────────
    def get_state(self) -> dict:
        idx = self.get_current_index()
        total = self.get_total()
        return {
            "matches":       self.get_all(),
            "current":       self.get_current(),
            "current_index": idx,
            "total":         total,
            "has_prev":      idx > 0,
            "has_next":      idx < total - 1,
            "stats":         self.get_stats(),
        }
