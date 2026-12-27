# wifilog

A terminal WiFi logger that tells you whose fault slow internet is: your WiFi or your ISP.

![demo](demo.png)

## Why I made it

My WiFi felt slow at night and I wanted to know why.

## How it works

About every 10 seconds, it pings your router and 1.1.1.1:

| Router | Internet | Verdict |
|---|---|---|
| bad | anything | WiFi problem |
| fine | bad | ISP problem |
| fine | fine | OK |

"Bad" means any lost pings, or an average over 50 ms.

## Install

Needs Linux with NetworkManager, `ping`, `ip`, `uv` and a 256-color terminal.

```bash
uv tool install git+https://github.com/Rokerpro/wifilog
```

## Use

```bash
wifilog record   # save samples, Ctrl+C to stop
wifilog          # open the dashboard, q to quit
```
