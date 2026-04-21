#!/usr/bin/env python3
"""Retro Pong game for the terminal using curses."""

import curses
import time
import random
import sys


PADDLE_HEIGHT = 4
BALL_CHAR = "●"
PADDLE_CHAR = "█"
WIN_SCORE = 7


def draw_border(win, height, width):
    win.attron(curses.color_pair(3))
    for x in range(width):
        win.addch(0, x, "═")
        win.addch(height - 1, x, "═")
    for y in range(height):
        win.addch(y, 0, "║")
        win.addch(y, width - 1, "║")
    win.addch(0, 0, "╔")
    win.addch(0, width - 1, "╗")
    win.addch(height - 1, 0, "╚")
    win.addch(height - 1, width - 1, "╝")
    win.attroff(curses.color_pair(3))


def draw_center_line(win, height, width):
    mid = width // 2
    win.attron(curses.color_pair(4))
    for y in range(1, height - 1):
        if y % 2 == 0:
            win.addch(y, mid, "┊")
    win.attroff(curses.color_pair(4))


def draw_paddle(win, y, x, color):
    win.attron(curses.color_pair(color))
    for i in range(PADDLE_HEIGHT):
        if 1 <= y + i <= win.getmaxyx()[0] - 2:
            win.addch(y + i, x, PADDLE_CHAR)
    win.attroff(curses.color_pair(color))


def draw_ball(win, y, x):
    win.attron(curses.color_pair(2) | curses.A_BOLD)
    if 1 <= y <= win.getmaxyx()[0] - 2 and 1 <= x <= win.getmaxyx()[1] - 2:
        try:
            win.addstr(y, x, BALL_CHAR)
        except curses.error:
            win.addch(y, x, "O")
    win.attroff(curses.color_pair(2) | curses.A_BOLD)


def draw_score(win, score_l, score_r, width):
    win.attron(curses.color_pair(5) | curses.A_BOLD)
    score_str = f"{score_l:2d}   {score_r:2d}"
    win.addstr(0, width // 2 - len(score_str) // 2, score_str)
    win.attroff(curses.color_pair(5) | curses.A_BOLD)


def show_splash(stdscr, height, width):
    stdscr.clear()
    lines = [
        "╔══════════════════════════════╗",
        "║   ██████╗ ██████╗ ███╗  ██╗ ║",
        "║   ██╔══██╗██╔══██╗████╗ ██║ ║",
        "║   ██████╔╝██║  ██║██╔██╗██║ ║",
        "║   ██╔═══╝ ██║  ██║██║╚████║ ║",
        "║   ██║     ██████╔╝██║ ╚███║ ║",
        "║   ╚═╝     ╚═════╝ ╚═╝  ╚══╝ ║",
        "╚══════════════════════════════╝",
        "",
        "    [1] Player vs AI",
        "    [2] Player vs Player",
        "",
        "  W/S  left paddle   ↑/↓  right paddle",
        "",
        "       Press 1 or 2 to start",
        "          Q to quit",
    ]
    start_y = max(0, height // 2 - len(lines) // 2)
    for i, line in enumerate(lines):
        x = max(0, width // 2 - len(line) // 2)
        if start_y + i < height - 1:
            try:
                stdscr.attron(curses.color_pair(5) if i < 8 else curses.color_pair(1))
                stdscr.addstr(start_y + i, x, line)
                stdscr.attroff(curses.color_pair(5) | curses.color_pair(1))
            except curses.error:
                pass
    stdscr.refresh()
    while True:
        key = stdscr.getch()
        if key in (ord("1"), ord("2")):
            return key == ord("2")
        if key in (ord("q"), ord("Q")):
            return None


def show_winner(stdscr, height, width, winner):
    msg = f"  Player {winner} Wins!  "
    sub = "Press R to restart  Q to quit"
    y = height // 2
    stdscr.attron(curses.color_pair(5) | curses.A_BOLD)
    stdscr.addstr(y, max(0, width // 2 - len(msg) // 2), msg)
    stdscr.attroff(curses.color_pair(5) | curses.A_BOLD)
    stdscr.attron(curses.color_pair(1))
    stdscr.addstr(y + 2, max(0, width // 2 - len(sub) // 2), sub)
    stdscr.attroff(curses.color_pair(1))
    stdscr.refresh()
    while True:
        key = stdscr.getch()
        if key in (ord("r"), ord("R")):
            return True
        if key in (ord("q"), ord("Q")):
            return False


def ai_move(paddle_y, ball_y, height):
    center = paddle_y + PADDLE_HEIGHT // 2
    if center < ball_y and paddle_y + PADDLE_HEIGHT < height - 1:
        return 1
    elif center > ball_y and paddle_y > 1:
        return -1
    return 0


def play(stdscr, two_player):
    height, width = stdscr.getmaxyx()

    ball_x = width // 2
    ball_y = height // 2
    angle = random.choice([-1, 1])
    dx = random.choice([-1, 1])
    dy = angle

    paddle_l = height // 2 - PADDLE_HEIGHT // 2
    paddle_r = height // 2 - PADDLE_HEIGHT // 2

    score_l = 0
    score_r = 0

    # speed: seconds per frame
    base_speed = 0.04
    speed = base_speed
    rally = 0

    stdscr.nodelay(True)
    stdscr.timeout(0)

    last_time = time.time()

    while True:
        now = time.time()
        if now - last_time < speed:
            key = stdscr.getch()
            paddle_l, paddle_r = _apply_input(key, two_player, paddle_l, paddle_r, height)
            time.sleep(0.005)
            continue

        last_time = now

        key = stdscr.getch()
        paddle_l, paddle_r = _apply_input(key, two_player, paddle_l, paddle_r, height)
        if key in (ord("q"), ord("Q")):
            return False

        if not two_player:
            move = ai_move(paddle_r, ball_y, height)
            paddle_r = max(1, min(height - PADDLE_HEIGHT - 1, paddle_r + move))

        # Move ball
        ball_x += dx
        ball_y += dy

        # Bounce top/bottom
        if ball_y <= 1:
            ball_y = 1
            dy = 1
        elif ball_y >= height - 2:
            ball_y = height - 2
            dy = -1

        # Left paddle collision
        if ball_x == 2 and paddle_l <= ball_y <= paddle_l + PADDLE_HEIGHT - 1:
            dx = 1
            hit_pos = ball_y - paddle_l
            dy = 1 if hit_pos > PADDLE_HEIGHT // 2 else -1
            rally += 1
            speed = max(0.018, base_speed - rally * 0.002)

        # Right paddle collision
        elif ball_x == width - 3 and paddle_r <= ball_y <= paddle_r + PADDLE_HEIGHT - 1:
            dx = -1
            hit_pos = ball_y - paddle_r
            dy = 1 if hit_pos > PADDLE_HEIGHT // 2 else -1
            rally += 1
            speed = max(0.018, base_speed - rally * 0.002)

        # Scoring
        scored = False
        if ball_x <= 1:
            score_r += 1
            scored = True
        elif ball_x >= width - 2:
            score_l += 1
            scored = True

        if scored:
            rally = 0
            speed = base_speed
            ball_x = width // 2
            ball_y = height // 2
            dx = random.choice([-1, 1])
            dy = random.choice([-1, 1])

        # Draw
        stdscr.erase()
        draw_border(stdscr, height, width)
        draw_center_line(stdscr, height, width)
        draw_score(stdscr, score_l, score_r, width)
        draw_paddle(stdscr, paddle_l, 1, 1)
        draw_paddle(stdscr, paddle_r, width - 2, 6)
        draw_ball(stdscr, ball_y, ball_x)

        # Labels
        stdscr.attron(curses.color_pair(4))
        try:
            stdscr.addstr(height - 1, 2, "P1:W/S")
            if two_player:
                stdscr.addstr(height - 1, width - 10, "P2:↑/↓")
            else:
                stdscr.addstr(height - 1, width - 6, "[AI]")
        except curses.error:
            pass
        stdscr.attroff(curses.color_pair(4))

        stdscr.refresh()

        if score_l >= WIN_SCORE or score_r >= WIN_SCORE:
            winner = 1 if score_l >= WIN_SCORE else 2
            time.sleep(0.5)
            return show_winner(stdscr, height, width, winner)

    return False


def _apply_input(key, two_player, paddle_l, paddle_r, height):
    if key in (ord("w"), ord("W")):
        paddle_l = max(1, paddle_l - 1)
    if key in (ord("s"), ord("S")):
        paddle_l = min(height - PADDLE_HEIGHT - 1, paddle_l + 1)
    if two_player:
        if key == curses.KEY_UP:
            paddle_r = max(1, paddle_r - 1)
        if key == curses.KEY_DOWN:
            paddle_r = min(height - PADDLE_HEIGHT - 1, paddle_r + 1)
    return paddle_l, paddle_r


def main(stdscr):
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()

    # color pairs
    curses.init_pair(1, curses.COLOR_WHITE, -1)     # normal text
    curses.init_pair(2, curses.COLOR_YELLOW, -1)    # ball
    curses.init_pair(3, curses.COLOR_CYAN, -1)      # border
    curses.init_pair(4, curses.COLOR_GREEN, -1)     # center line / labels
    curses.init_pair(5, curses.COLOR_MAGENTA, -1)   # score / title
    curses.init_pair(6, curses.COLOR_RED, -1)       # right paddle

    while True:
        two_player = show_splash(stdscr, *stdscr.getmaxyx())
        if two_player is None:
            break
        result = play(stdscr, two_player)
        if not result:
            break


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
    print("Thanks for playing Pong!")
