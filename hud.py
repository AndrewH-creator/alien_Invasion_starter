
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Display the redesigned retro HUD, including
         scores, high scores, levels, and remaining lives.
Date Updated: December 13, 2026
"""

import pygame


class HUD:
    """Manage the retro heads-up display."""

    def __init__(self, game) -> None:
        """Initialize the HUD and its fonts."""

        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.game_stats = game.game_stats

        self.label_font = pygame.font.SysFont(
            [
                self.settings.ui_font_name,
                self.settings.fallback_font_name
            ],
            18,
            bold=True
        )

        self.value_font = pygame.font.SysFont(
            [
                self.settings.ui_font_name,
                self.settings.fallback_font_name
            ],
            28,
            bold=True
        )

        self.panel_height = 80

    def _draw_stat(self, label, value, center_x) -> None:
        """Draw an individual HUD statistic."""

        label_image = self.label_font.render(
            label,
            True,
            self.settings.title_color
        )

        label_rect = label_image.get_rect(
            center=(center_x, 20)
        )

        value_image = self.value_font.render(
            str(value),
            True,
            self.settings.text_color
        )

        value_rect = value_image.get_rect(
            center=(center_x, 52)
        )

        self.screen.blit(label_image, label_rect)
        self.screen.blit(value_image, value_rect)

    def draw(self) -> None:
        """Draw the HUD panel and current game statistics."""

        panel = pygame.Surface(
            (self.settings.screen_w, self.panel_height),
            pygame.SRCALPHA
        )

        panel.fill((15, 30, 60, 230))

        self.screen.blit(panel, (0, 0))

        pygame.draw.line(
            self.screen,
            self.settings.title_color,
            (0, self.panel_height),
            (self.settings.screen_w, self.panel_height),
            3
        )

        section_width = self.settings.screen_w // 4

        stats = [
            ("SCORE", f"{self.game_stats.score:06d}"),
            ("HIGH SCORE", f"{self.game_stats.hi_score:06d}"),
            ("LEVEL", f"{self.game_stats.level:02d}"),
            ("LIVES", f"{self.game_stats.ships_left:02d}")
        ]

        for index, (label, value) in enumerate(stats):

            center_x = (
                index * section_width
                + section_width // 2
            )

            self._draw_stat(label, value, center_x)
