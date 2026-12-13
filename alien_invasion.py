
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Manage the main game loop, custom assets, alien fleet,
         collisions, explosion effects, and player lives.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import sys
import pygame

from settings import Settings
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from game_stats import GameStats

# Final Submission features remain disabled.
from button import Button
from hud import HUD


class AlienInvasion:
    """Manage the Pixel Space Invasion game."""

    def __init__(self) -> None:
        """Initialize the game, assets, player, and alien fleet."""

        pygame.init()

        self.settings = Settings()
        self.settings.initialize_dynamic_settings()

        # Configure the game window
        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )

        pygame.display.set_caption(self.settings.name)

        # Load the custom background
        self.bg = pygame.image.load(
            self.settings.bg_file
        ).convert()

        self.bg = pygame.transform.scale(
            self.bg,
            (self.settings.screen_w, self.settings.screen_h)
        )

        # Initialize game controls
        self.running = True
        self.game_active = False
        self.game_over = False
        self.clock = pygame.time.Clock()

        # Track player lives without activating the HUD
        self.game_stats = GameStats(self)

        # Initialize custom sound effects
        pygame.mixer.init()

        self.laser_sound = pygame.mixer.Sound(
            self.settings.laser_sound
        )
        self.laser_sound.set_volume(1.0)

        self.impact_sound = pygame.mixer.Sound(
            self.settings.impact_sound
        )
        self.impact_sound.set_volume(0.8)
        # Initialize menu button sound
        self.button_sound = pygame.mixer.Sound(
            self.settings.button_sound
        )

        self.button_sound.set_volume(
            self.settings.button_volume
        )

        # Initialize player and lasers
        self.arsenal = Arsenal(self)
        self.ship = Ship(self, self.arsenal)

        # Initialize the custom V-shaped alien fleet
        self.alien_fleet = AlienFleet(self)

        # Store active explosion visual effects
        self.explosions = []

        # Initialize the main menu Play button.
        self.play_button = Button(self, 'PLAY')
        self.HUD = HUD(self)
        # Initialize menu fonts
        self.title_font = pygame.font.Font(
            self.settings.font_file,
            self.settings.title_font_size
        )

        self.subtitle_font = pygame.font.SysFont(
            [
                self.settings.ui_font_name,
                self.settings.fallback_font_name
            ],
            self.settings.subtitle_font_size,
            bold=True
        )

    def run_game(self) -> None:
        """Run the main Milestone 2 game loop."""

        while self.running:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self.arsenal.update_bullets()
                self.alien_fleet.update_fleet()
                self._check_collisions()

            self._update_explosions()
            self._update_screen()

            self.clock.tick(self.settings.FPS)

        pygame.quit()
        sys.exit()

    def _check_collisions(self) -> None:
        """Handle alien, laser, player, and screen collisions."""

        # Detect collisions between lasers and aliens
        collisions = self.alien_fleet.check_collisions(
            self.arsenal.bullets
        )

        if collisions:
            self.impact_sound.play()
            self.game_stats.update(collisions)

            print(f"Score: {self.game_stats.score}")

            for alien in collisions:
                self._create_explosion(alien.rect.midbottom)

        # Detect collisions between the player and aliens
        if self.ship.check_collisions(
            self.alien_fleet.fleet
        ):
            self._check_game_status()
            return

        # Detect aliens reaching the bottom of the screen
        if self.alien_fleet.check_fleet_bottom():
            self._check_game_status()
            return

        # Create another fleet when all aliens are destroyed
        if self.alien_fleet.check_destroyed_status():
            self.game_stats.update_level()
            self.settings.increase_difficulty()
            self._reset_level()

    def _create_explosion(self, position) -> None:
        """Create a temporary pixel explosion at an alien's position."""

        explosion = {
            'position': position,
            'start_time': pygame.time.get_ticks()
        }

        self.explosions.append(explosion)

    def _update_explosions(self) -> None:
        """Remove explosion effects after their duration expires."""

        current_time = pygame.time.get_ticks()

        self.explosions = [
            explosion
            for explosion in self.explosions
            if current_time - explosion['start_time']
            < self.settings.explosion_duration
        ]

    def _draw_explosions(self) -> None:
        """Draw animated pixel-style explosion effects."""

        current_time = pygame.time.get_ticks()

        for explosion in self.explosions:
            x, y = explosion['position']

            elapsed = current_time - explosion['start_time']

            progress = (
                elapsed / self.settings.explosion_duration
            )

            size = max(
                4,
                int(self.settings.explosion_size * (1 - progress))
            )

            # Draw the orange outer explosion
            pygame.draw.rect(
                self.screen,
                self.settings.explosion_color,
                (
                    x - size // 2,
                    y - size // 6,
                    size,
                    max(2, size // 3)
                )
            )

            pygame.draw.rect(
                self.screen,
                self.settings.explosion_color,
                (
                    x - size // 6,
                    y - size // 2,
                    max(2, size // 3),
                    size
                )
            )

            # Draw the yellow explosion center
            inner_size = max(2, size // 3)

            pygame.draw.rect(
                self.screen,
                self.settings.explosion_inner_color,
                (
                    x - inner_size // 2,
                    y - inner_size // 2,
                    inner_size,
                    inner_size
                )
            )

    def _check_game_status(self) -> None:
        """Remove a player life and determine whether the game ends."""

        self.game_stats.lose_ship()

        self._create_explosion(self.ship.rect.center)
        self.impact_sound.play()

        print(
            f"Ships remaining: {self.game_stats.ships_left}"
        )

        if not self.game_stats.is_game_over():
            self._reset_level()
            self.ship._center_ship()

        else:
            self.game_active = False
            self.game_over = True

            self.arsenal.bullets.empty()
            self.game_stats.save_scores()

            self.ship.moving_left = False
            self.ship.moving_right = False

            pygame.mouse.set_visible(True)
            self._play_game_over_music()
            print("GAME OVER")


    def _play_background_music(self) -> None:
        """Play continuous background music during gameplay."""

        pygame.mixer.music.stop()

        pygame.mixer.music.load(
            str(self.settings.background_music)
        )

        pygame.mixer.music.set_volume(
            self.settings.music_volume
        )

        pygame.mixer.music.play(-1)

    def _play_game_over_music(self) -> None:
        """Play repeating music during the game-over screen."""

        pygame.mixer.music.stop()

        pygame.mixer.music.load(
            str(self.settings.game_over_music)
        )

        pygame.mixer.music.set_volume(
            self.settings.game_over_volume
        )

        pygame.mixer.music.play(-1)


    def _start_game(self) -> None:
        """Start a new game and reset gameplay settings."""

        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()

        self.arsenal.bullets.empty()
        self.explosions.clear()

        self.alien_fleet.create_fleet()
        self.ship._center_ship()

        self.ship.moving_left = False
        self.ship.moving_right = False

        self.game_over = False
        self.game_active = True

        pygame.mouse.set_visible(False)

        # Play button sound and start gameplay music
        self.button_sound.play()
        self._play_background_music()




    def _reset_level(self) -> None:
        """Clear remaining lasers and create a new alien fleet."""

        self.arsenal.bullets.empty()
        self.alien_fleet.create_fleet()



    def _draw_menu(self) -> None:
        """Draw the main menu or game-over screen."""

        overlay = pygame.Surface(
            (self.settings.screen_w,
             self.settings.screen_h),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 15, 185))
        self.screen.blit(overlay, (0, 0))

        center_x = self.settings.screen_w // 2
        center_y = self.settings.screen_h // 2

        if self.game_over:
            title = "GAME OVER"
            title_color = self.settings.game_over_color

            subtitle = (
                f"FINAL SCORE: {self.game_stats.score}"
            )

            self.play_button._prep_msg("PLAY AGAIN")

        else:
            title = "PIXEL SPACE INVASION"
            title_color = self.settings.title_color
            subtitle = "RETRO ARCADE EDITION"

            self.play_button._prep_msg("PLAY")

        title_image = self.title_font.render(
            title, True, title_color
        )

        title_rect = title_image.get_rect(
            center=(center_x, center_y - 130)
        )

        self.screen.blit(title_image, title_rect)

        subtitle_image = self.subtitle_font.render(
            subtitle, True,
            self.settings.subtitle_color
        )

        subtitle_rect = subtitle_image.get_rect(
            center=(center_x, center_y - 65)
        )

        self.screen.blit(subtitle_image, subtitle_rect)

        controls = [
            "LEFT / RIGHT - MOVE",
            "SPACE - FIRE",
            "Q - QUIT"
        ]

        for index, control in enumerate(controls):
            image = self.subtitle_font.render(
                control, True,
                self.settings.text_color
            )

            rect = image.get_rect(
                center=(
                    center_x,
                    center_y + 155 + index * 35
                )
            )

            self.screen.blit(image, rect)

        self.play_button.draw()


    def _update_screen(self) -> None:
        """Draw the background, player, lasers, aliens, and effects."""

        # Draw the custom space background
        self.screen.blit(self.bg, (0, 0))

        # Draw custom lasers
        self.arsenal.draw_bullets()

        # Draw the custom spaceship
        self.ship.draw()

        # Draw the custom alien fleet
        self.alien_fleet.draw()

        # Draw active pixel explosions
        self._draw_explosions()

        if self.game_active:
            self.HUD.draw()
        else:
            self._draw_menu()

        pygame.display.flip()

    def _check_events(self) -> None:
        """Handle keyboard, mouse, and window events."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if not self.game_active:
                        if self.play_button.check_clicked(event.pos):
                            self._start_game()

    def _check_keyup_events(self, event) -> None:
        """Stop spaceship movement when movement keys are released."""

        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _check_keydown_events(self, event) -> None:
        """Handle spaceship movement, laser firing, and quitting."""

        if event.key == pygame.K_q:
            self.running = False

        elif self.game_active:

            if event.key == pygame.K_RIGHT:
                self.ship.moving_right = True

            elif event.key == pygame.K_LEFT:
                self.ship.moving_left = True

            elif event.key == pygame.K_SPACE:
                self.ship.fire()
                self.laser_sound.play()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
