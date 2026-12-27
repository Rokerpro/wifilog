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

print(verdict(0, 2, 0, 4))
print(verdict(20, 50.6, 0, 18))
print(verdict(0, 2.8, 0, 56))
print(verdict(100, None, 100, None))