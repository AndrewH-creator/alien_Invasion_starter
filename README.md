# Pixel Space Invasion — Track 2: Custom Game Assets

## Project Overview

Pixel Space Invasion is a 2D arcade-style space game created using Python and Pygame. This project builds upon the original Alien Invasion starter game.

I selected Track 2: Custom Game Assets to transform the original game into a retro pixel-themed experience with custom graphics, sound effects, visual effects, music, and a redesigned user interface.

**Developer:** Andrew Hissong

**Project Branch:** track_2_assets

## Milestone 1 — Core Player Assets and Theme

- Custom retro pixel spaceship
- Custom space background
- Custom laser graphic
- Custom laser firing sound
- Updated game window title
- Player movement and firing functionality

### Milestone 1 Demo

https://youtu.be/NHu4Z5suBHA

## Milestone 2 — Alien Assets and Visual Effects

- Custom alien graphics
- Unique V-shaped alien fleet formation
- Custom pixel explosion visual effects
- Custom explosion sound effects
- Alien fleet movement and collision detection

### Milestone 2 Demo

https://youtu.be/yJqsb54SZio

## Final Project — User Interface and Audio

The final project introduces a complete retro arcade interface and game-state management system.

### User Interface

- Redesigned main menu
- Custom Play button with mouse hover effects
- Redesigned game-over screen
- Play Again functionality
- Press Start 2P title font
- Courier New web-safe UI font with a monospace fallback
- Custom cyan and dark-blue color scheme

### Heads-Up Display

- Live player score
- Persistent high score
- Current level
- Remaining player lives
- Automatic updates during gameplay

### Audio

- Custom button click sound
- Continuous looping background music during gameplay
- Looping game-over music
- Automatic music transitions between game states
- Custom laser and explosion sound effects

### Game State Logic

The game begins on the main menu and waits for the player to click Play. Once gameplay begins, the player can move, fire lasers, earn points, and progress through increasingly difficult levels.

When the player loses all remaining lives, gameplay stops and the game-over screen appears. Background music is replaced with game-over music.

Clicking Play Again resets the player's score, lives, level, and difficulty while preserving the saved high score.

## Controls

| Control | Action |
|---|---|
| Left Arrow | Move left |
| Right Arrow | Move right |
| Spacebar | Fire laser |
| Left Mouse Click | Select Play or Play Again |
| Q | Quit game |

## Installation and Running

Clone the repository:

```bash
git clone -b track_2_assets https://github.com/AndrewH-creator/alien_Invasion_starter.git
```

Navigate to the project directory:

```bash
cd alien_Invasion_starter
```

Install the required dependency:

```bash
python -m pip install -r requirements.txt
```

Run the game:

```bash
python alien_invasion.py
```

## Technologies Used

- Python
- Pygame Community Edition
- Git and GitHub
- JSON
- Pathlib
- Custom PNG graphics
- OGG audio files



## Conclusion

This project demonstrates custom asset integration, object-oriented programming, event handling, persistent data storage, audio management, game-state logic, and user interface design. The final version combines the original game mechanics with a customized retro arcade experience.

## Demo Videos

**Milestone 1 Demo:** https://youtu.be/NHu4Z5suBHA

**Milestone 2 Demo:** (https://youtu.be/yJqsb54SZio)

**Final Project Demo:** https://youtu.be/iWQkVW5SOqg


## Final Capstone Presentation

### Technical Postmortem Slide Deck

(https://studentcscc-my.sharepoint.com/:p:/g/personal/ahissong1_student_cscc_edu/IQBL120gKK1TQqrasoHzdfYsAQnLbJUBHWNNRrZ6il1ChVI?e=lwHadq)

### Recorded Video Presentation

(https://youtu.be/CYj0zyBH9ww)

