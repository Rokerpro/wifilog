import curses
from curses import wrapper
import time
import sys
from wifilog.store import latest, connect, record
from wifilog.verdict import verdict

def draw(stdscr):
    curses.init_pair(1,196, curses.COLOR_BLACK)
    curses.init_pair(2,46, curses.COLOR_BLACK)
    stdscr.timeout(100)
    db = connect()
    while True:
        stdscr.erase()
        row = latest(db)
        if row is None:
            stdscr.addstr(0,0, "No data yet - run: wifilog record")
        else:
            when, name, level, r_loss, r_avg, net_loss, net_avg = row
            stdscr.addstr(0, 0, f"{name}   {level} dBm")
            stdscr.addstr(1, 0, f"router   loss {r_loss:.0f}%  {r_avg} ms")
            stdscr.addstr(2, 0, f"internet   loss {net_loss:.0f}% {net_avg} ms")
            result = verdict(r_loss, r_avg, net_loss, net_avg)
            if result =="OK":
                stdscr.addstr(3,0, result, curses.color_pair(2))
            else:
                stdscr.addstr(3,0, result, curses.color_pair(1))

        stdscr.refresh()
        a = stdscr.getch()
        if a==ord("q"):
            break
def main():
    if "record" in sys.argv:
        record()
    else:
        wrapper(draw)