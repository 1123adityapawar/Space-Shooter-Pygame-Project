# Space Shooter

**A full-screen arcade shooter built with Python and Pygame.**

Rocks are falling and you're the last line of defence. Blast them before a single one crosses the red danger line. Built as a college Computer Graphics (CGR) project.

## Gameplay

- Move your ship left and right and shoot down the falling rocks
- A new rock appears every 0.65 seconds, each falling at a random speed
- Every hit earns 5 points
- One rock past the danger line ends the run

## Controls

| Action | Input |
|---|---|
| Move left | `A` or `←` |
| Move right | `D` or `→` |
| Shoot | `Space` or left mouse button |
| Start / restart | `Enter` |
| Quit | `Alt` + `F4` |

## Under the hood

- **Delta-time movement**, so speeds don't depend on the frame rate
- **Object-oriented design**, with `Rock` and `Laser` classes handling their own movement and drawing
- **Tuned hitboxes**, shrunk independently of the sprites for fairer collisions
- **Screen-aware layout**, with a fixed-width play area centred on the display
- **Start and Game Over screens** with blinking prompts
- **Timer reset after menus**, which stops time spent on a menu from making rocks jump forward

## Built with

| Tool | Role |
|---|---|
| Python 3 | Game logic |
| Pygame | Rendering, input, timing and collision detection |
| Aseprite | Sprite art |

## Getting started

You need Python 3 installed.

```bash
git clone https://github.com/1123adityapawar/Space-Shooter-Pygame-Project.git
cd Space-Shooter-Pygame-Project
pip install pygame
python main.py
```

## Project structure

```
├── main.py             # Game loop, input, spawning, collisions and score
├── ui/
│   └── game_screens.py # Start and Game Over screens
├── utils/
│   ├── classes.py      # Rock and Laser classes
│   └── notes.txt       # Development notes on Pygame concepts
├── assets/             # Sprites and background
└── fonts/              # VCR and Pixellari fonts
```

## Author

**Aditya Pawar**
