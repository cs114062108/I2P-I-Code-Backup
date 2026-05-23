h, v, a = map(int, input().split())
S = h - 5500
t = (-v + (v**2 - 4*0.5*a*(-S))**0.5) / (2*0.5*a)
print(int(t))
