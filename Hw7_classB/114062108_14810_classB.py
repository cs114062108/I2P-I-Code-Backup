fib = [0, 1]
def fib_gen(limit):
    for i in range(limit):
        if i > len(fib) - 1:
            fib.append(fib[i-2] + fib[i-1])
        yield fib[i]

def filter_gen(gen, condition):
    for x in gen:
        if condition(x):
            yield x

N, K = map(int, input().split())
L = []
for _ in range(N):
    line = input().split()
    cmd = line[0]
    if cmd == "fib":
        L.insert(int(line[1]), fib_gen(int(line[2])))
    elif cmd == "push":
        L.insert(int(line[1]), int(line[2]))
    elif cmd == "pop":
        L.pop(int(line[1]))
    elif cmd == "filter":
        comparison, value = line[1], int(line[2])
        i = 0
        L_temp = L[:]
        for it in L:
            if isinstance(it, int):
                if (comparison == "lower" and it >= value) or (comparison == "higher" and it <= value):
                    L_temp.pop(i)
                    continue
            else:
                if comparison == "lower":
                    condition = lambda x, v=value: x < v
                elif comparison == "higher":
                    condition = lambda x, v=value: x > v
                L_temp[i] = filter_gen(it, condition)
            i += 1
        L = L_temp[:]

if K == 0:
    exit()
counter = 0
for it in L:
    if isinstance(it, int):
        print(it)
        counter += 1
        if counter >= K:
            exit()
    else:
        for num in it:
            print(num)
            counter += 1
            if counter >= K:
                exit()
