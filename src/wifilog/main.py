import curses
from curses import wrapper

def draw(stdscr):
    stdscr.clear()
    stdscr.addstr(15,60,"Hello")
    stdscr.addstr(10,10,"I am great")
    stdscr.refresh()
    stdscr.getch()

def main():
    wrapper(draw)