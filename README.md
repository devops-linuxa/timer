# Timer

A minimal terminal countdown timer with big ASCII digits.

```text
 █████  ███████      █████   █████
██   ██ ██      ██  ██   ██ ██   ██
██   ██ ██          ██   ██ ██   ██
██   ██ ██████      ██   ██ ██   ██
██   ██      ██     ██   ██ ██   ██
██   ██      ██ ██  ██   ██ ██   ██
 █████  ██████       █████   █████
```

## Features

- Large `MM:SS` countdown display
- Automatically scales to the current terminal size
- Single-file Python script with no third-party dependencies
- Graceful exit on `Ctrl+C`

## Requirements

- Python 3
- A terminal with `curses` support
  - Linux/macOS: included with Python
  - Windows: install `windows-curses`

## Usage

Run with the default duration (60 seconds):

```bash
python3 main.py
```

Run with a custom duration in seconds:

```bash
python3 main.py 300
```

You can also run it directly:

```bash
./main.py 90
```

## Controls

- `Ctrl+C` — stop the timer and exit

## How it works

The script renders block digits using `curses`, recalculates the scale on each frame, and updates the display until the countdown reaches zero.
