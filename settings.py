
"""
Program Name: Pixel Space Invasion - Track 2
Author: Andrew Hissong
Purpose: Store game configuration settings, custom asset paths,
         player movement, alien fleet formation, visual effects,
         and redesigned user interface settings.
Starter Code Links: https://github.com/AndrewH-creator/alien_Invasion_starter
Date Updated: December 13, 2026
"""

from pathlib import Path


class Settings:
    """Store configuration values for Pixel Space Invasion."""

    def __init__(self) -> None:
        """Initialize screen settings, custom assets, and game values."""

        # Game title and screen settings
        self.name: str = 'Pixel Space Invasion - Track 2'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60

        # Locate assets using pathlib for cross-platform support
        assets = Path(__file__).resolve().parent / 'Assets'
        images = assets / 'images'
        sounds = assets / 'sound'

        # Custom retro pixel background and spaceship
        self.bg_file = images / 'space.png'
        self.ship_file = images / 'ship_0000.png'

        # Difficulty settings
        self.difficulty_scale = 1.1

        # Persistent high score storage
        self.scores_file = assets / 'files' / 'scores.json'

        # Spaceship dimensions
        self.ship_w = 64
        self.ship_h = 64

        # Custom laser image and sound effects
        self.bullet_file = images / 'bullet_01.png'
        self.laser_sound = sounds / 'laserLarge_000.ogg'
        self.impact_sound = sounds / 'explosionCrunch_001.ogg'
        # Final project audio assets
        self.button_sound = sounds / 'button_click.ogg'
        self.background_music = sounds / 'background_music.ogg'
        self.game_over_music = sounds / 'game_over_music.ogg'

        # Audio volume settings
        self.button_volume = 0.7
        self.music_volume = 0.4
        self.game_over_volume = 0.5

        # Custom alien asset
        self.alien_file = images / 'enemy_01.png'
        self.alien_w = 64
        self.alien_h = 64

        # V-shaped fleet formation
        self.fleet_rows = 5
        self.fleet_spacing_x = 90
        self.fleet_spacing_y = 65
        self.fleet_start_y = 110

        # Pixel explosion visual effect
        self.explosion_duration = 350
        self.explosion_color = (255, 150, 30)
        self.explosion_inner_color = (255, 240, 100)
        self.explosion_size = 40

        # Redesigned retro button settings
        self.button_w = 300
        self.button_h = 70
        self.button_color = (15, 30, 60)
        self.button_hover_color = (30, 80, 120)
        self.button_border_color = (0, 220, 255)

        # Retro user interface colors
        self.text_color = (255, 255, 255)
        self.title_color = (0, 220, 255)
        self.subtitle_color = (180, 200, 230)
        self.game_over_color = (255, 80, 80)

        # User interface font sizes
        self.button_font_size = 24
        self.HUD_font_size = 20
        self.title_font_size = 40
        self.subtitle_font_size = 18
        # Web-safe font preferences
        self.ui_font_name = "Courier New"
        self.fallback_font_name = "monospace"

        # Custom retro pixel font
        self.font_file = (
            assets / 'Fonts'
            / 'Silkscreen'
            / 'PressStart2P-Regular.ttf'
        )

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        """Initialize player, bullet, and fleet gameplay settings."""

        # Player movement and lives
        self.ship_speed = 5
        self.starting_ship_count = 3

        # Custom laser properties
        self.bullet_w = 25
        self.bullet_h = 60
        self.bullet_speed = 7
        self.bullet_amount = 5

        # Alien fleet movement
        self.fleet_speed = 2
        self.fleet_drop_speed = 40
        self.fleet_direction = 1
        self.alien_points = 50

    def increase_difficulty(self) -> None:
        """Increase ship and fleet speeds as the game progresses."""

        self.ship_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
