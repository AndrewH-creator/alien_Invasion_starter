
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Manage custom alien sprites, movement, positioning,
         screen boundaries, and rendering.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet


class Alien(Sprite):
    """Represent an individual alien in the custom fleet."""

    def __init__(self, fleet: 'AlienFleet', x: float, y: float) -> None:
        """Initialize the alien image, dimensions, and starting position."""

        super().__init__()

        self.fleet = fleet
        self.screen = fleet.screen
        self.boundaries = fleet.screen.get_rect()
        self.settings = fleet.settings

        # Load the custom retro pixel alien image
        self.image = pygame.image.load(
            self.settings.alien_file
        ).convert_alpha()

        # Scale the alien to the configured dimensions
        self.image = pygame.transform.scale(
            self.image,
            (self.settings.alien_w, self.settings.alien_h)
        )

        # Set the alien's starting position
        self.rect = self.image.get_rect()
        self.rect.x = int(x)
        self.rect.y = int(y)

        # Store precise movement coordinates
        self.x = float(x)
        self.y = float(y)

    def update(self) -> None:
        """Move the alien horizontally in the fleet's direction."""

        self.x += (
            self.settings.fleet_speed
            * self.settings.fleet_direction
        )

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def check_edges(self) -> bool:
        """Return True when the alien reaches either screen edge."""

        return (
            self.rect.right >= self.boundaries.right
            or self.rect.left <= self.boundaries.left
        )

    def draw_alien(self) -> None:
        """Draw the custom alien sprite on the game screen."""

        self.screen.blit(self.image, self.rect)
