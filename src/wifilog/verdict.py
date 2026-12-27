def bad(loss, avg):
    if avg == None:
        return True
    elif loss>0:
        return True
    elif avg >50:
        return True
    else:
        return False

def verdict(r_loss, r_avg, net_loss, net_avg):
    if bad(r_loss, r_avg):
        return"WiFi problem"
    elif bad(net_loss, net_avg):
        return"ISP problem"
    else:
         return"OK"