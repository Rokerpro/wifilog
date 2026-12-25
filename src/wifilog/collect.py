import subprocess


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
print(ping("192.0.2.1"))