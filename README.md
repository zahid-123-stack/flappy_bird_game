# Flappy Bird Game

A classic Flappy Bird game implementation in Python using Pygame.

## Features

- 🐦 Smooth bird physics with gravity
- 🌬️ Randomly generated pipes with varying gaps
- 🎮 Simple one-button gameplay
- 📊 Score tracking
- 🎨 Colorful graphics
- 🔄 Game states (menu, playing, game over)

## Requirements

- Python 3.7+
- Pygame 2.5.2

## Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

1. Run the game:
```bash
python flappy_bird.py
```

2. **Starting the game:**
   - Press `SPACE` or click the mouse to start

3. **Playing:**
   - Press `SPACE` or click the mouse to make the bird flap/jump
   - Avoid colliding with the pipes and ground
   - Fly through the gaps between pipes to score points

4. **Game Over:**
   - When you hit a pipe or the ground, the game ends
   - Press `SPACE` or click to restart

## Game Mechanics

- **Gravity**: The bird continuously falls due to gravity
- **Flapping**: Pressing SPACE/clicking gives the bird an upward boost
- **Pipes**: Appear at regular intervals with random gap positions
- **Scoring**: You get 1 point each time you successfully pass through a pipe gap
- **Collision**: The game ends if you hit any pipe or the ground/ceiling

## Controls

| Action | Key |
|--------|-----|
| Flap/Jump | `SPACE` or Mouse Click |
| Start Game | `SPACE` or Mouse Click |
| Restart | `SPACE` or Mouse Click (after game over) |

## Game Display

- **Top Left**: Current score
- **Center**: Game title, instructions, or game over message
- **Background**: Light blue sky with brown ground

Enjoy the game! 🎮
