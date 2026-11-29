
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Manage player lives, game statistics, and saved scores
         for the custom retro pixel space game.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import json
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class GameStats:
    """Manage player lives and game statistics."""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Initialize game statistics and player lives."""

        self.game = game
        self.settings = game.settings
        self.path = self.settings.scores_file

        self.max_score = 0
        self.hi_score = 0

        # Final Submission: saved score loading remains disabled.
        # self.init_saved_scores()

        self.reset_stats()

    def reset_stats(self) -> None:
        """Reset player lives and prepare future scoring values."""

        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def lose_ship(self) -> None:
        """Remove one player life without allowing negative lives."""

        self.ships_left = max(0, self.ships_left - 1)

    def is_game_over(self) -> bool:
        """Return True when the player has no remaining lives."""

        return self.ships_left <= 0

    # Final Submission scoring methods.
    # These methods are preserved but are not called in Milestone 2.

    def init_saved_scores(self) -> None:
        """Load the previously saved high score from a JSON file."""

        if self.path.exists() and self.path.stat().st_size > 0:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else:
            self.hi_score = 0
            self.save_scores()

    def save_scores(self) -> None:
        """Save the current high score to a JSON file."""

        scores = {
            'hi_score': self.hi_score
        }

        contents = json.dumps(scores, indent=4)

        try:
            self.path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            self.path.write_text(contents)

        except OSError as e:
            print(f'Error saving scores: {e}')

    def update(self, collisions) -> None:
        """Update scoring statistics after alien collisions."""

        self._update_score(collisions)
        self._update_max_score()
        self._update_hi_score()

    def _update_max_score(self) -> None:
        """Update the maximum score for the current game."""

        if self.score > self.max_score:
            self.max_score = self.score

    def _update_score(self, collisions) -> None:
        """Award points for each destroyed alien."""

        self.score += (
            len(collisions) * self.settings.alien_points
        )

    def _update_hi_score(self) -> None:
        """Update the high score when the current score exceeds it."""

        if self.score > self.hi_score:
            self.hi_score = self.score

    def update_level(self) -> None:
        """Increase the current game level by one."""

        self.level += 1
