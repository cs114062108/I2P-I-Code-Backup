def queue():
    Q = []
    # uhhh
    l, r = 0, 0

    def show():
        nonlocal l, r
        print(Q[l:r])

    def push(v):
        nonlocal l, r
        Q.append(int(v))
        r += 1

    def pop():
        nonlocal l, r
        if l == r:
            print("empty")
        else:
            print(Q[l])
            l += 1

    def size():
        nonlocal l, r
        print(r-l)

    def clear():
        nonlocal l, r
        Q.clear()
        l, r = 0, 0

    D = {
        #fill the command here
        "show": lambda: show(),
        "push": lambda: push(words[1]),
        "pop": lambda: pop(),
        "size": lambda: size(),
        "clear": lambda: clear()
    }

    for _ in range(n):
        line = input()

        words = line.split()
        cmd = words[0]
        
        ##call the command here
        D[cmd]()

n = int(input())
queue()
