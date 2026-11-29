
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Manage the custom spaceship, including its image,
         position, movement, laser firing, and collision detection.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal


class Ship:
    """Represent the player's custom retro pixel spaceship."""

    def __init__(
        self, game: 'AlienInvasion', arsenal: 'Arsenal'
    ) -> None:
        """Initialize the ship image, position, and movement controls."""

        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = self.screen.get_rect()

        # Load the custom spaceship image
        self.image = pygame.image.load(
            self.settings.ship_file
        ).convert_alpha()

        # Resize the spaceship to its configured dimensions
        self.image = pygame.transform.scale(
            self.image,
            (self.settings.ship_w, self.settings.ship_h)
        )

        # Create the ship rectangle and center it
        self.rect = self.image.get_rect()
        self._center_ship()

        # Track movement using the arrow keys
        self.moving_right = False
        self.moving_left = False

        # Connect the ship to its laser arsenal
        self.arsenal = arsenal

    def _center_ship(self) -> None:
        """Position the spaceship at the bottom center of the screen."""

        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)

    def update(self) -> None:
        """Update the spaceship position during each game frame."""

        self._update_ship_movement()

    def _update_ship_movement(self) -> None:
        """Move the spaceship horizontally within screen boundaries."""

        temp_speed = self.settings.ship_speed

        # Move the spaceship horizontally
        if self.moving_right:
            self.x += temp_speed

        if self.moving_left:
            self.x -= temp_speed

        # Prevent the spaceship from leaving the screen
        self.x = max(
            self.boundaries.left,
            min(
                self.x,
                self.boundaries.right - self.rect.width
            )
        )

        # Update the ship rectangle
        self.rect.x = int(self.x)

    def draw(self) -> None:
        """Draw the custom spaceship image on the game screen."""

        self.screen.blit(self.image, self.rect)

    def fire(self) -> None:
        """Fire a custom laser using the Arsenal class."""

        self.arsenal.fire_bullet()

    def check_collisions(self, other_group) -> bool:
        """Return True when the spaceship collides with an alien."""

        return pygame.sprite.spritecollideany(
            self, other_group
        ) is not None
