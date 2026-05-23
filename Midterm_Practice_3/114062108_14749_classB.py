n = int(input())
count = 0
a_max = round(n**(1/3))    # assume a <= b <= c
a = 1
while a <= a_max:
    n_div_a = n/a
    b_max = round(n_div_a**0.5)
    b = a
    while b <= b_max:
        c_max = int(n_div_a/b)
        if a*b*c_max >= n:
            c_max -= 1
        if c_max < b: break
        if a == b:
            count += 1 + (c_max - b) * 3
        else:
            count += 3 + (c_max - b) * 6
        b += 1
    a += 1
print(count)
