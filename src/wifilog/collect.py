import subprocess
import time

def ping(host):
    result = subprocess.run(
    ["ping", "-c", "5", "-i", "0.2", "-W", "1", host],
    capture_output=True,
    text=True,
    )
    avg = None
    loss = 100
    lines = result.stdout.splitlines()
    for line in lines:
        if "packet loss" in line:
            cut = line.split("%")[0]
            loss = float(cut.split()[-1])
        elif "rtt" in line:
            avg = float(line.split('/')[4])
    return loss, avg

def router():
    result = subprocess.run(
        ["ip", "route", "show", "default"],
        capture_output=True,
        text=True,
    )
    ip = None
    if result.stdout:
        ip = result.stdout.split()[2]
    return ip

def sample():
    period = time.time()
    network = ssid()
    level = signal()
    address = router()
    if address:
        r_loss, r_avg = ping(address)
    else:
        r_avg = None
        r_loss = 100
    net_loss, net_avg = ping("1.1.1.1")
    return period, network, level,r_loss,r_avg,net_loss,net_avg

def signal():
    path = "/proc/net/wireless"
    level = None
    with open(path,"r")as file:
        for line in file:
            if "wlp2s0" in line:
                level = float(line.split()[3])
        return level

def ssid():
    name = None
    result = subprocess.run(
        ["nmcli", "-t","-f","active,ssid", "dev", "wifi", "list","--rescan", "no"],
        capture_output=True,
        text=True,
        )
    lines = result.stdout.splitlines()
    for line in lines:
        if line.startswith("yes"):
            name = line.split(":",1)[1]
    return name
print(sample())