# Snake Game

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Pygame CE](https://img.shields.io/badge/Pygame_CE-2.5.3-green.svg)

A classic Snake game built with Python and Pygame Community Edition. Collect the
food to grow the snake, increase your score, and avoid hitting the walls or your
own body.

![Snake game screenshot](assets/snake.png)

## Features

- Grid-based snake movement
- Score and persistent high-score tracking
- Randomly placed food
- Wall and self-collision detection
- Game-over screen with quick restart
- Background music and a sound effect when food is collected
- Linear gradient background with a visible grid
- Session activity logged to `logs/sessions.log`

## Controls

| Key                     | Action                               |
| ----------------------- | ------------------------------------ |
| Arrow keys              | Move the snake                       |
| `Escape`              | Quit and save the current high score |
| Close window            | Quit and save the current high score |
| Any key after game over | Restart after a short delay          |

The snake starts with no direction. Press an arrow key to begin moving.

## Requirements

- Python 3
- Pygame Community Edition

## Installation

Run all commands from a terminal at the repository root.

1. Clone the repository:

   ```bash
   git clone https://github.com/tpreisig/snake-game.git
   cd snake-game
   ```
2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   For Windows user, activate the environment with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```
3. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Run the game

With the virtual environment activated:

```bash
python game.py
```

Run the command from the project root so the game can find the files in `audio/`,
`assets/`, and `high_score.txt`.

## Configuration

Game settings are stored in [`config.py`](config.py), including:

- Window size and frame rate
- Grid and snake dimensions
- Movement speed and update delay
- Background, grid, snake, food, and text colors

For example, `SCREEN_SIZE`, `GRID_CELL_SIZE`, and `DELAY` can be changed to
adjust the board size, spacing, or movement timing.

## Project structure

```text
snake-game/
├── game.py              # Main game loop and Pygame setup
├── config.py            # Display, movement, and color settings
├── requirements.txt     # Python dependency
├── high_score.txt       # Stored high score
├── audio/               # Background music and collection sound
├── assets/              # README image assets
├── utils/
│   ├── __init__.py
│   └── logutils.py      # Session logging
└── logs/
    └── sessions.log      # Session start records
```

The high score is written to `high_score.txt` when it is beaten and the game is
closed. Session starts are appended to `logs/sessions.log`.

## License

This project is licensed under the [MIT License](LICENSE).

## Author

Maintained by [@tpreisig](https://github.com/tpreisig).
