
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Create a custom retro Play button with hover effects.
Date Updated: December 13, 2026
"""

import pygame


class Button:
    """Manage the custom retro menu button."""

    def __init__(self, game, msg) -> None:
        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.boundaries = self.screen.get_rect()

        self.font = pygame.font.SysFont(
            [
                self.settings.ui_font_name,
                self.settings.fallback_font_name
            ],
            self.settings.button_font_size,
            bold=True
        )

        self.rect = pygame.Rect(
            0, 0,
            self.settings.button_w,
            self.settings.button_h
        )

        self.rect.center = (
            self.boundaries.centerx,
            self.boundaries.centery + 70
        )

        self._prep_msg(msg)

    def _prep_msg(self, msg) -> None:
        """Prepare the button text."""

        self.msg_image = self.font.render(
            msg, True, self.settings.text_color
        )

        self.msg_image_rect = self.msg_image.get_rect(
            center=self.rect.center
        )

    def draw(self) -> None:
        """Draw the button with a mouse hover effect."""

        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            color = self.settings.button_hover_color
        else:
            color = self.settings.button_color

        pygame.draw.rect(
            self.screen, color, self.rect,
            border_radius=8
        )

        pygame.draw.rect(
            self.screen,
            self.settings.button_border_color,
            self.rect,
            width=3,
            border_radius=8
        )

        self.screen.blit(
            self.msg_image,
            self.msg_image_rect
        )

    def check_clicked(self, mouse_pos) -> bool:
        """Check whether the player clicked the button."""

        return self.rect.collidepoint(mouse_pos)
