n = int(input())
pair_b = [0]*n
pair_c = [0]*n
pair_index = 0
count = 1       # init for (1, 1, 1, n-1)
n_minus_d = 1   # d <= n-1
while n_minus_d < n - 1:
    n_minus_d += 1
    b_max = round(n_minus_d**0.5)

    #a_dict = {}
    pair_index = 0
    count += 3      # for (1, 1, n_minus_d, d)
    a = 1
    b = 2
    while b <= b_max:
        if n_minus_d % b == 0:
            c = n_minus_d // b
            if c < b:
                break
            #a_dict[b] = c
            pair_b[pair_index] = b
            pair_c[pair_index] = c
            pair_index += 1
            if a == b:
                if b == c:
                    count += 1
                else:
                    count += 3
            elif b == c:
                count += 3
            else:
                count += 6
            print(a, b, c, n-n_minus_d, count, a_max, b_max)
        b += 1

    a_max = round(n_minus_d**(1/3))    # assume a <= b <= c
    #for a, n_div_a in a_dict.items():
    index = 0
    while index < pair_index:
        a = pair_b[index]
        n_div_a = pair_c[index]
        if a > a_max:
            break
        b_max = round(n_div_a**0.5)
        b = a
        while b <= b_max:
            if n_div_a % b == 0:
                c = n_div_a // b
                if c < b:
                    break
                if a == b:
                    if b == c:
                        count += 1
                    else:
                        count += 3
                elif b == c:
                    count += 3
                else:
                    count += 6
                print(a, b, c, n-n_minus_d, count, a_max, b_max)
            b += 1
        index += 1
print(count)
