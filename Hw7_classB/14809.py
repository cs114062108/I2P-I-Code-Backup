from functools import reduce

class Country:
    def __init__(self, money, tariff):
        self.money = money
        self.tariff = tariff

"""
def func_comp(*funcs):
    # Do something here
    #
    F = None
    for (f, num) in funcs:
        if F:
            F = lambda x: f(F(x), num)
        else:
            F = lambda x: f(x, num)
    F = lambda x: F(x)
    #
    f = funcs[0][0]
    #num = funcs[0][1]
    funcs[0][0] = lambda x: f(x, funcs[0][1])
    for i in range(1, len(funcs)):
        f = funcs[i][0]
        #num = funcs[i][1]
        ff = funcs[i-1][0]
        funcs[i][0] = lambda x: f(ff(x), funcs[i][1])
    F = lambda x: funcs[len(funcs)-1][0](x)
    #
    #
    return F
"""
def func_comp(*fs):
    F = lambda x: reduce(lambda front, back: back(front), fs, x)
    return F

def make_func(i):
    if i == 0:
        return lambda x: funcs[0](x, nums[0])
    else:
        return lambda x: funcs[i](make_func(i-1)(x), nums[i])

t, n = map(int, input().split())
countries = {}
for _ in range(t):
    line = input().split()
    country_name, money, tariff_start = \
        line[0], float(line[1]), float(line[2])
    countries[country_name] = Country(money, tariff_start)

funcs = []
nums = []
funcs_nums = []
for _ in range(n):
    line = input().split()
    command = line[0]
    num = int(line[1])
    if command == "add":
        # Do something here
        funcs.append(lambda a, b=num: a + b)
        #nums.append(num)
        #funcs_nums.append((lambda a, b: a + b, num))
    elif command == "sub":
        # Do something here
        funcs.append(lambda a, b=num: a - b)
        #nums.append(num)
        #funcs_nums.append((lambda a, b: a - b, num))
    elif command == "div":
        # Do something here
        if num != 0:
            funcs.append(lambda a, b=num: a / b)
            #nums.append(num)
            #funcs_nums.append((lambda a, b: a / b, num))
        else:
            funcs.append(lambda a, b=0: a + b)
            #nums.append(0)
            #funcs_nums.append((lambda a, b: a + b, 0))
    elif command == "mul":
        # Do something here
        funcs.append(lambda a, b=num: a * b)
        #nums.append(num)
        #funcs_nums.append((lambda a, b: a * b, num))
    elif command == "mod":
        # Do something here
        if num != 0:
            funcs.append(lambda a, b=num: a % b)
            #nums.append(num)
            #funcs_nums.append((lambda a, b: a % b, num))
        else:
            funcs.append(lambda a, b=0: a + b)
            #nums.append(0)
            #funcs_nums.append((lambda a, b: a + b, 0))

F = func_comp(*funcs)
#F = make_func(n-1)
# Continue this code
money = 0
for name, country in countries.items():
    tariff = F(country.tariff)
    if tariff > 100: tariff = 100
    #print(f"name, tariff = {name}, {tariff}") # debug
    money += country.money * (tariff/100)
    country_money = country.money * (1 - (tariff/100))
    country_money = round(country_money, 1)
    print(f"{name}: {country_money}")
money = round(money, 1)
print(money)
