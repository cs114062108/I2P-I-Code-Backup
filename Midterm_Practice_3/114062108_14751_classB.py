#s = "".join(sorted(input()))
#t = "".join(sorted(input()))
s = input()
t = input()
d = 0
sS = set(s); tS = set(t)
mS = sS - tS
for c in mS:
    d += s.count(c)
aS = sS & tS
for c in aS:
    diff = s.count(c) - t.count(c)
    if diff > 0:
        d += diff
print(d)
