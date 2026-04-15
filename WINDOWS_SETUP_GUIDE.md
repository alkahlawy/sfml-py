# SFML Python Setup Guide (Windows)

This file is for Windows only and uses Python 3.10 with `.venv-sfml`.

## Windows Setup

1. Open PowerShell in your project folder:

```powershell
cd path\to\your\project
```

2. Create and activate a dedicated environment:

```powershell
py -3.10 -m venv .venv-sfml
.\.venv-sfml\Scripts\Activate.ps1
```

3. Install SFML from pip:

```powershell
python -m pip install --upgrade pip setuptools wheel
pip install sfml
```

4. Validate install:

```powershell
python -c "import sfml; print('SFML import OK')"
python smoke_test_sfml.py
python starter_game.py
```

## Optional: Conda Setup (if Conda is installed)

```powershell
conda create -n sfml-py310 python=3.10 -y
conda activate sfml-py310
python -m pip install --upgrade pip setuptools wheel
pip install sfml
python -c "import sfml; print('SFML import OK')"
python smoke_test_sfml.py
python starter_game.py
```

Windows one-shot quickstart:

```powershell
cd path\to\your\project; py -3.10 -m venv .venv-sfml; .\.venv-sfml\Scripts\Activate.ps1; python -m pip install --upgrade pip setuptools wheel; pip install sfml; python -c "import sfml; print('SFML import OK')"
```
