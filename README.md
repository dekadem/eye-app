# Eye Rest

Minimal cross-platform app that blanks your screen for **20 seconds** every **20 minutes**.

Works on macOS, Windows, and Linux.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python3 eye_rest.py
```

Test mode (blank after 3s, lasts 3s, repeats every 60s):

```bash
python3 eye_rest.py --test
```

While the screen is blank, press **any key** or **click** to dismiss early. The overlay runs in a separate process and is force-killed if it hangs, so it cannot lock up your machine.

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--interval MS` | 1200000 (20 min) | Time between blank screens |
| `--blank MS` | 20000 (20 s) | How long the screen stays blank |
| `--test` | off | 3s delay, 3s blank, 60s repeat |

## Requirements

- Python 3.10+
- pygame (`pip install -r requirements.txt`)

## Background use

Keep a terminal open, or run detached:

```bash
nohup python3 eye_rest.py > /dev/null 2>&1 &
```

On macOS you can also add the command to **Login Items** so it starts at boot.
