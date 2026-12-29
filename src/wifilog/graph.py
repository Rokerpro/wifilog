def graph(values):
    BLOCKS = "▁▂▃▄▅▆▇█"
    text = ""
    for value in values:
        if value is None:
            text += "x"
        else:       
            ping = min(value,100)
            ping = int((ping/100)*7)
            text += BLOCKS[ping]
    return text
