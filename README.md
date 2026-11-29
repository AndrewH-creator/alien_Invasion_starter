
# Pixel Space Invasion — Track 2: Custom Game Assets

## Project Overview

Pixel Space Invasion is a 2D space shooter created using Python and Pygame. This project builds upon the original Alien Invasion tutorial game.

I selected **Track 2: Custom Game Assets** to transform the original game into a retro pixel-themed space shooter with custom graphics, sound effects, animations, and an updated user interface.

## Milestone 1 — Core Player Assets & Theme

For Milestone 1, I customized the following game elements:

- **Spaceship:** Replaced the original ship with a retro pixel-style spaceship.
- **Background:** Added a custom space background.
- **Laser:** Replaced the original bullet graphic with a custom laser image.
- **Laser Sound:** Added a custom laser firing sound.
- **Game Caption:** Changed the window title to "Pixel Space Invasion - Track 2."

The player can move left and right using the arrow keys and fire lasers using the spacebar.

## Milestone 2 — Fleet, Collisions & Visual Polish

For Milestone 2, I expanded the game with the following features:

- **Custom Aliens:** Replaced the original alien graphics with custom retro pixel-style enemies.
- **Unique Fleet Formation:** Replaced the rectangular fleet with a V-shaped formation consisting of nine aliens.
- **Fleet Movement:** Aliens move horizontally, reverse direction at screen edges, and move downward.
- **Collision Detection:** Lasers destroy aliens when they collide.
- **Explosion Sound:** Added a custom explosion sound when an alien is destroyed.
- **Visual Effects:** Created an animated orange and yellow pixel-style explosion effect.
- **Player Lives:** The player starts with three lives and loses a life when an alien collides with the spaceship or reaches the bottom of the screen.
- **Difficulty Progression:** The fleet and player movement speeds increase after an entire fleet is destroyed.
- **Game Over:** Gameplay stops when the player loses all three lives.
- **Screen Boundaries:** Improved spaceship movement to prevent the player from leaving the screen.
- **Documentation:** Updated file headers, class docstrings, and method docstrings.

The custom fleet formation, alien graphics, explosion effects, and sound effects continue to support the retro pixel space theme established in Milestone 1.

The HUD, scoring system, and Play button remain disabled until the Final Submission.

## Game Controls

| Key | Action |
|---|---|
| Left Arrow | Move spaceship left |
| Right Arrow | Move spaceship right |
| Spacebar | Fire laser |
| Q | Quit game |

## Running the Game

1. Install Python.
2. Clone or download the GitHub repository.
3. Open the project in VS Code.
4. Switch to the `track_2_assets` branch.
5. Install dependencies using `python -m pip install -r requirements.txt`.
6. Run the game using `python alien_invasion.py`.

## Custom Assets

| Asset | Filename |
|---|---|
| Space Background | space.png |
| Spaceship | ship_0000.png |
| Laser | bullet_01.png |
| Alien | enemy_01.png |
| Laser Sound | laserLarge_000.ogg |
| Explosion Sound | explosionCrunch_001.ogg |
| Retro Pixel Font | PressStart2P-Regular.ttf |

The retro pixel font is reserved for the redesigned user interface in the Final Submission.

All asset paths are managed using Python's pathlib library for cross-platform compatibility.

## Project Files

| File | Purpose |
|---|---|
| alien_invasion.py | Main game loop, collisions, and visual effects |
| settings.py | Game configuration and asset paths |
| ship.py | Spaceship movement and collision detection |
| bullet.py | Custom laser projectiles |
| arsenal.py | Laser management |
| alien.py | Custom alien sprites and movement |
| alien_fleet.py | V-shaped fleet formation and management |
| game_stats.py | Player lives and game statistics |
| button.py | Play button for Final Submission |
| hud.py | Heads-up display for Final Submission |
| requirements.txt | Required Python dependencies |
| .gitignore | Excludes temporary and unnecessary files |

## Final Submission — Complete Thematic Reskin & UI Redesign

Planned improvements include:

- Redesigned Play button
- Redesigned HUD and scoring layout
- Custom retro pixel fonts
- Button click sound effects
- Continuous background music during gameplay
- Game-over music
- Active and inactive game states
- Game restart functionality
- Final gameplay testing and documentation

## Version Control

All custom asset development is maintained on the `track_2_assets` branch of the original Alien Invasion GitHub repository.

Changes are committed throughout development to document progress across each milestone.

## Demo Videos

**Milestone 1 Demo:** https://youtu.be/NHu4Z5suBHA

**Milestone 2 Demo:** (https://youtu.be/yJqsb54SZio)

**Final Project Demo:** Coming soon

## Asset Credits

Custom asset filenames and their original source links are documented separately in the project's asset credits file.
