
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Create and manage a custom V-shaped alien fleet,
         fleet movement, screen boundaries, and collisions.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class AlienFleet:
    """Manage the custom V-shaped alien fleet."""

    def __init__(self, game: 'AlienInvasion') -> None:
        """Initialize fleet settings and create the alien formation."""

        self.game = game
        self.screen = game.screen
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()

        self.create_fleet()

    def create_fleet(self) -> None:
        """Create a centered V-shaped formation of custom aliens."""

        self.fleet.empty()
        self.settings.fleet_direction = 1

        center_x = (
            self.settings.screen_w - self.settings.alien_w
        ) // 2

        rows = self.settings.fleet_rows
        spacing_x = self.settings.fleet_spacing_x
        spacing_y = self.settings.fleet_spacing_y
        start_y = self.settings.fleet_start_y

        # Create both sides of the V formation
        for row in range(rows):
            offset = (rows - 1 - row) * spacing_x
            current_y = start_y + row * spacing_y

            if offset == 0:
                # Create the single alien at the bottom of the V
                self._create_alien(center_x, current_y)
            else:
                # Create the left and right sides of the V
                self._create_alien(
                    center_x - offset, current_y
                )

                self._create_alien(
                    center_x + offset, current_y
                )

    def _create_alien(self, current_x: int, current_y: int) -> None:
        """Create an alien and add it to the fleet group."""

        new_alien = Alien(self, current_x, current_y)
        self.fleet.add(new_alien)

    def _check_fleet_edges(self) -> None:
        """Reverse and lower the fleet when it reaches a screen edge."""

        for alien in self.fleet:
            moving_right = self.settings.fleet_direction == 1
            moving_left = self.settings.fleet_direction == -1

            right_edge = (
                alien.rect.right >= self.settings.screen_w
            )

            left_edge = alien.rect.left <= 0

            if (
                (moving_right and right_edge)
                or (moving_left and left_edge)
            ):
                self.settings.fleet_direction *= -1
                self._drop_alien_fleet()
                break

    def _drop_alien_fleet(self) -> None:
        """Move every alien downward by the configured distance."""

        for alien in self.fleet:
            alien.y += self.settings.fleet_drop_speed
            alien.rect.y = int(alien.y)

    def update_fleet(self) -> None:
        """Check screen boundaries and update alien movement."""

        self._check_fleet_edges()
        self.fleet.update()

    def draw(self) -> None:
        """Draw all active aliens on the game screen."""

        for alien in self.fleet:
            alien.draw_alien()

    def check_collisions(self, other_group):
        """Detect collisions and remove collided aliens and bullets."""

        return pygame.sprite.groupcollide(
            self.fleet,
            other_group,
            True,
            True
        )

    def check_fleet_bottom(self) -> bool:
        """Return True if any alien reaches the bottom of the screen."""

        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True

        return False

    def check_destroyed_status(self) -> bool:
        """Return True when every alien has been destroyed."""

        return not self.fleet
