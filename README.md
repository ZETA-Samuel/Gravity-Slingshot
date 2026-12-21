# Gravity Slingshot

A Pygame game where you launch a moon using gravity from Earth, Jupiter, or a black hole. Pull back the moon, aim for the target ring, and hold it inside the ring to complete each level.

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer
- Pygame

## Download the Project

```powershell
git clone <repository-url>
cd Gravity-Slingshot
```

If you already downloaded the project, open a terminal in the project folder.

## Install Dependencies

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Upgrade pip and install Pygame:

```powershell
python -m pip install --upgrade pip
python -m pip install pygame
```

If PowerShell prevents virtual environment activation, allow scripts for the current terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the Game

Make sure the virtual environment is activated, then run:

```powershell
python main.py
```

Keep the terminal in the repository root. The game loads images from the `assets` folder using relative paths.

## Controls

- **Left mouse drag:** Pull back the moon to aim
- **Release left mouse:** Launch the moon
- **R:** Reset the current level
- **N:** Continue to the next level after winning
- **Q:** Quit the game
- **Window close button:** Quit the game

## Objective

The moon is launched from the left side of the screen. Enter the target ring and keep the moon inside it for half a second to win. If it collides with the central object, press `R` to retry.

## Troubleshooting

- If `pygame` is reported as missing, activate the virtual environment and run `python -m pip install pygame` again.
- If `python` is not recognized, install Python and enable **Add Python to PATH** during installation, or open the project using a Python-enabled terminal.
- Run `python main.py` from the folder that contains `main.py` and `assets`.
