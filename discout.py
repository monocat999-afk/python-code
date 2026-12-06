def applyD(total, member, code):
    d = 0
    if member:
        d += 10
    if code == "SAVE15":
        d += 15
    d = min(d, 100)
    return total * (100 - d) / 100


T = 1000
M = True
C = "SAVE15"

bills = applyD(T, M, C)
print(bills)
