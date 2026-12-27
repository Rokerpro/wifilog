import curses
from curses import wrapper
import time
import sys
from wifilog.store import record

def draw(stdscr):
    curses.init_pair(1,curses.COLOR_RED, curses.COLOR_BLACK)
    stdscr.timeout(100)
    red = False
    while True:
        stdscr.erase()
        if red:
            stdscr.addstr(time.strftime("%H:%M:%S", time.localtime()), curses.color_pair(1))
        else:
            stdscr.addstr(time.strftime("%H:%M:%S", time.localtime()))
        stdscr.refresh()
        a = stdscr.getch()
        if a == ord("r"):
            red = not red
        elif a==ord("q"):
            break
def main():
    if "record" in sys.argv:
        record()
    else:
        wrapper(draw)