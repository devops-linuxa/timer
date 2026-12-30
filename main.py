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
          "   ",
          "██ ",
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

        def render_char(ch):
            if ch == ':':
                block = []
                offset = scale // 2
                top_start = scale + offset
                bot_start = 5 * scale - offset
                dot = "".join(c * scale for c in "██ ")
                empty = "".join(c * scale for c in "   ")
                for i in range(7 * scale):
                    if top_start <= i < top_start + scale or bot_start <= i < bot_start + scale:
                        block.append(dot)
                    else:
                        block.append(empty)
                return block
            block = []
            for row in DIGITS[ch]:
                expanded = "".join(c * scale for c in row)
                for _ in range(scale):
                    block.append(expanded)
            return block

        blocks = [render_char(ch) for ch in value]
        gap = " " * scale
        scaled = [gap.join(block[i] for block in blocks) for i in range(7 * scale)]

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

