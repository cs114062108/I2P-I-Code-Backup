n = int(input())
prime = [0]*666000
primeindex = [0]
total_0 = [0]*n
total_1 = [0]*n
pair = {}

def factor_num(num: int, max_to_search: int):
    index = primeindex[0]
    i = 0
    not_found = True
    while i < index:
        f = prime[i]
        if f > max_to_search:
            break
        if num % f == 0:
            total_0[num] = f
            total_1[num] = num // f
            not_found = False
            break
        i += 1
    if not_found: # it is a new prime
        prime[index] = num
        primeindex[0] += 1

def calculate_factor_pair(num: int, b_max: int, b_now: int, num_now: int):
    num_next = total_1[num_now]
    if num_next == 0: # num_now is a prime
        if b_now > 1:
            c = num // b_now
            if c < b_now: return
            pair[b_now] = c
        else:
            c = num
        b_now *= num_now
        if b_now > b_max: return
        c = c // num_now
        if c < b_now: return
        pair[b_now] = c
        return
    calculate_factor_pair(num, b_max, b_now, num_next)
    b_now *= total_0[num_now]
    if b_now > b_max: return
    calculate_factor_pair(num, b_max, b_now, num_next)

factor_dict = {}
#max_record = 100000
count = 1       # init for (1, 1, 1, n-1)
n_minus_d = 1 # d <= n-1
while n_minus_d < n - 1:
    n_minus_d += 1
    b_max = round(n_minus_d**0.5)
    factor_num(n_minus_d, b_max+1)

    pair = {}
    count += 3      # for (1, 1, n_minus_d, d)
    #"""
    calculate_factor_pair(n_minus_d, b_max, 1, n_minus_d)
    for b, c in pair.items():
        if b == c:
            count += 3
        else:
            count += 6
        #print(1, b, c, n-n_minus_d, count, b_max)
    #if n_minus_d < max_record:
    #    factor_dict[n_minus_d] = pair

    a_max = round(n_minus_d**(1/3))    # assume a <= b <= c
    for a, n_div_a in pair.items():
        if a > a_max:
            continue
        if n_div_a in factor_dict:
            b_dict = factor_dict[n_div_a]
            for b in b_dict:
                if b < a:
                    continue
                c = b_dict[b]
                if a == b:
                    if b == c:
                        count += 1
                    else:
                        count += 3
                elif b == c:
                    count += 3
                else:
                    count += 6
            if len(factor_dict) > 100000:
                del factor_dict[n_div_a]
                #print(a, b, c, n-n_minus_d, count, a_max)
        else:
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
                    #print(a, b, c, n-n_minus_d, count, a_max, b_max)
                b += 1
print(count)
