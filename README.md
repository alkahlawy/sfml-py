# sfml-py

Simple SFML games and setup scripts for Python.

## Included Games and Scripts

- `tasks/smoke_test_sfml.py`: quick SFML runtime check
- `tasks/starter_game.py`: basic movement demo
- `tasks/food_game.py`: catch-the-food game
- `tasks/tictactoe.py`: Tic-Tac-Toe game

## Requirements

- Python 3.10+ (3.10 recommended for `sfml==3.0.2.0`)
- pip
- Windows or macOS

Dependencies are listed in `requirements.txt`.

## Quick Start (Windows)

```powershell
py -3.10 -m venv .venv-sfml
.\.venv-sfml\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run scripts:

```powershell
python tasks\smoke_test_sfml.py
python tasks\starter_game.py
python tasks\food_game.py
python tasks\tictactoe.py
```

## Quick Start (macOS)

```bash
python3.10 -m venv .venv-sfml
source .venv-sfml/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run scripts:

```bash
python tasks/smoke_test_sfml.py
python tasks/starter_game.py
python tasks/food_game.py
python tasks/tictactoe.py
```

## Setup Guides

- `SETUP_GUIDE.md` (macOS)
- `WINDOWS_SETUP_GUIDE.md` (Windows)
