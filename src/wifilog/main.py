import curses
from curses import wrapper
import time
import sys
from wifilog.store import latest, connect, record, history, hourly
from wifilog.verdict import verdict
from wifilog.graph import graph

def draw(stdscr):
    curses.use_default_colors()
    curses.curs_set(0)
    curses.init_pair(1,196, -1)
    curses.init_pair(2,46, -1)
    stdscr.timeout(1000)
    db = connect()
    while True:
        stdscr.erase()
        height, width = stdscr.getmaxyx()
        row = latest(db)
        if height<12 or width<75:
            stdscr.addstr(0,0, "window too small")
        elif row is None:
            stdscr.addstr(0,0, "No data yet - run: wifilog record")
        else:
            when, name, level, r_loss, r_avg, net_loss, net_avg = row
            stdscr.addstr(0, 0, f"{name}   {level} dBm")
            stdscr.addstr(1, 0, f"router   loss {r_loss:.0f}%  {r_avg} ms")
            stdscr.addstr(2, 0, f"internet loss {net_loss:.0f}%  {net_avg} ms")
            result = verdict(r_loss, r_avg, net_loss, net_avg)
            if result =="OK":
                stdscr.addstr(3,0, result, curses.color_pair(2))
            else:
                stdscr.addstr(3,0, result, curses.color_pair(1))
            pings = history(db)
            router_pings = [pair[0] for pair in pings]
            stdscr.addstr(5, 0, "router   " + graph(router_pings))
            net_pings = [pair[1] for pair in pings]
            stdscr.addstr(6, 0, "internet " + graph(net_pings))
            bars =""
            labels = ""
            for hour, avg in hourly(db):
                bars += graph([avg]) * 2 + " "
                labels += hour + " "
            stdscr.addstr(8, 0, "Average internet ping by hour")
            stdscr.addstr(9, 0, bars)
            stdscr.addstr(10, 0, labels)

        stdscr.refresh()
        a = stdscr.getch()
        if a==ord("q"):
            break
def main():
    if "record" in sys.argv:
        record()
    else:
        wrapper(draw)