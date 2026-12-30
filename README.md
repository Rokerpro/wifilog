# wifilog

A terminal WiFi logger that tells you whose fault slow internet is: your WiFi or your ISP.

![demo](demo.png)

## Why I made it

My WiFi felt slow at night and I wanted to know why.

## What I found

I recorded two evenings at home. At 8 pm the router stayed fast, but the internet didn't:

| Evening | Router | Internet | Samples marked "ISP problem" |
|---|---|---|---|
| 28 Dec, 8 pm | 3.0 ms | 96.8 ms | 73% |
| 29 Dec, 8 pm | 2.8 ms | 140.3 ms | 94% |

These are median pings. Around 6 pm the internet ping was about 5 ms, so it wasn't my WiFi.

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

## The graphs

- Each block is one sample, with the newest on the right. The graphs show the last 60 samples, about 10 minutes.
- Taller means slower. A full block is 100 ms or more.
- `x` means no reply.
- The bottom chart is the average internet ping for each hour of the day, across everything you've recorded.

The window needs to be at least 75 columns by 12 rows.

## Your data

Samples are saved in `~/wifilog.db` on your computer, including your WiFi name. wifilog doesn't upload them anywhere. Delete the file to start over.

## License

[MIT](LICENSE)
