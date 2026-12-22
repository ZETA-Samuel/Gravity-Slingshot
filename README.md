# Gravity Slingshot

A Pygame game where you launch a moon using gravity from Earth, Jupiter, or a black hole. Pull back the moon, aim for the target ring, and hold it inside the ring to complete each level.

## Proof of the game running:

![Earth PNG](proof/earth.png)
![Jupiter PNG](proof/jupiter.png)

## Why I made this game?
This week's topic was astronomy and since I am a huge astrophysics fan I decided to merge the gravitational pull of heavenly bodies with angry birds mechanics.
You can easily run this game in your computer locally by following the guide provided down below.

## Download and Play the Browser Version

1. Open the [GitHub Releases page](https://github.com/ZETA-Samuel/Gravity-Slingshot/releases).
2. Select the latest release and download **Gravity-Slingshot-Web.zip** from its **Assets** section.
3. Extract the ZIP file to a folder on your computer.
4. Open `index.html` from the extracted folder in a modern web browser. Keep the `assets` folder beside `index.html` so the game images load correctly.

No Python installation or dependencies are needed for the browser version. Drag the moon to aim and release to launch; press **R** to reset or **N** to advance after winning a level.

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer
- Pygame

## Download the Project

```powershell
git clone https://github.com/ZETA-Samuel/Gravity-Slingshot.git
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


## Made by: Sargam Subedi
