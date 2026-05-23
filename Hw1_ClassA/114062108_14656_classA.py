n, m = map(int, input().split()) # legs n, tails m
h = 0; h += m
c = int((n - 4*h) / 2)
print(c, h) # cowboys, horses
