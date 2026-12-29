#!/usr/bin/env python3

import curses
import sys
import time

DIGITS = {
    '0': [" █████ ",
          "██   ██",
          "██   ██",
          "██   ██",
          "██   ██",
          "██   ██",
          " █████ "],
    '1': ["   ██  ",
          " ████  ",
          "   ██  ",
          "   ██  ",
          "   ██  ",
          "   ██  ",
          " ██████"],
    '2': [" █████ ",
          "██   ██",
          "     ██",
          "   ███ ",
          " ██    ",
          "██     ",
          "███████"],
    '3': ["██████ ",
          "     ██",
          "     ██",
          " █████ ",
          "     ██",
          "     ██",
          "██████ "],
    '4': ["██   ██",
          "██   ██",
          "██   ██",
          "███████",
          "     ██",
          "     ██",
          "     ██"],
    '5': ["███████",
          "██     ",
          "██     ",
          "██████ ",
          "     ██",
          "     ██",
          "██████ "],
    '6': [" █████ ",
          "██     ",
          "██     ",
          "██████ ",
          "██   ██",
          "██   ██",
          " █████ "],
    '7': ["███████",
          "     ██",
          "    ██ ",
          "   ██  ",
          "  ██   ",
          "  ██   ",
          "  ██   "],
    '8': [" █████ ",
          "██   ██",
          "██   ██",
          " █████ ",
          "██   ██",
          "██   ██",
          " █████ "],
    '9': [" █████ ",
          "██   ██",
          "██   ██",
          " ██████",
          "     ██",
          "     ██",
          " █████ "],
    ':': ["   ",
          "██ ",
          "   ",
          "   ",
          "██ ",
          "   ",
          "   "]
}


def main(stdscr, duration):
    curses.curs_set(0)
    end = time.monotonic() + duration

    while True:
        remaining = max(0, int(end - time.monotonic()))
        minutes, seconds = divmod(remaining, 60)
        value = f"{minutes:02d}:{seconds:02d}"

        h, w = stdscr.getmaxyx()

        # Подбираем максимальный размер цифр
        base_h, base_w = 7, len(value) * 8 - 1
        scale = max(1, min(h // base_h, w // base_w))

        lines = []
        for row in range(7):
            line = " ".join(
                DIGITS[ch][row] for ch in value
            )
            lines.append(line)

        scaled = []
        for line in lines:
            expanded = "".join(
                ch * scale for ch in line
            )
            for _ in range(scale):
                scaled.append(expanded)

        stdscr.erase()

        y = max(0, (h - len(scaled)) // 2)
        x = max(0, (w - len(scaled[0])) // 2)

        for i, line in enumerate(scaled):
            if y + i < h:
                try:
                    stdscr.addstr(y + i, x, line[:w-x], curses.A_BOLD)
                except curses.error:
                    pass

        stdscr.refresh()

        if remaining == 0:
            break

        time.sleep(0.05)


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    try:
        curses.wrapper(main, duration)
    except KeyboardInterrupt:
        pass

