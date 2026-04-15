# SFML Python Setup Guide (Mac)

This file is for macOS only and uses Python 3.10 with `.venv-sfml`.

## Mac Setup

1. Open Terminal and go to your project folder:

```bash
cd /path/to/your/project
```

2. If Python 3.10 is missing, install it once:

```bash
brew install python@3.10
```

3. Create and activate a dedicated environment:

```bash
python3.10 -m venv .venv-sfml
source .venv-sfml/bin/activate
```

4. Install SFML via pip:

```bash
python -m pip install --upgrade pip setuptools wheel
pip install sfml
```

5. Validate install:

```bash
python -c "import sfml; print('SFML import OK')"
python smoke_test_sfml.py
python starter_game.py
```

## Optional: Conda Setup (if Conda is installed)

```bash
conda create -n sfml-py310 python=3.10 -y
conda activate sfml-py310
python -m pip install --upgrade pip setuptools wheel
pip install sfml
python -c "import sfml; print('SFML import OK')"
python smoke_test_sfml.py
python starter_game.py
```

Mac one-shot quickstart (copy/paste):

```bash
cd /path/to/your/project && (command -v python3.10 >/dev/null || brew install python@3.10) && python3.10 -m venv .venv-sfml && source .venv-sfml/bin/activate && python -m pip install --upgrade pip setuptools wheel && pip install sfml && python -c "import sfml; print('SFML import OK')"
```
