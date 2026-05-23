# p.80
M, N = map(int, input().split()) # queens, size

def solve(prev, solved):
    global tot
    x = prev+1
    unsolved = M-solved # previous unsolved and solved
    now = solved+1
    #print(f"x = {x}")
    #print(f"now = {now}")
    if solved + (N-x) < M:
        return
    
    for y in range(N):
        if (y_chosen[y] == 0) and (rgt_up[(N-1)-(y-x)] == 0) and (rgt_dn[y+x] == 0):
            y_chosen[y] = 1
            rgt_up[(N-1)-(y-x)] = 1
            rgt_dn[y+x] = 1
            #print(f"tot = {tot}")
            if now < M:
                #print(f"{now} < {M}")
                solve(x, now)
            else:
                tot += (N-1)-x+1
            y_chosen[y] = 0
            rgt_up[(N-1)-(y-x)] = 0
            rgt_dn[y+x] = 0
    #print(f"x = {x}")
    if x < (N-1)-unsolved+1:
        solve(x, solved)

if M > N:
    print(0)
elif M == 0:
    print(1)
else:
    y_chosen = [0] * N
    rgt_up = [0] * (2*N-1)
    rgt_dn = [0] * (2*N-1)
    tot = 0
    x = 0
    now = 1
    for y in range(N):
        y_chosen[y] = 1
        rgt_up[(N-1)-(y-x)] = 1
        rgt_dn[y+x] = 1
        if now < M:
            solve(x, 1)
        else:
            tot += (N-1)-x+1
        y_chosen[y] = 0
        rgt_up[(N-1)-(y-x)] = 0
        rgt_dn[y+x] = 0
    print(tot)
    