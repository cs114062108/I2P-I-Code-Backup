# p.80
M, N = map(int, input().split()) # queens, size
"""
fac = [0, 1]
for i in range(2, N+1):
    fac.append(0)
    fac[i] = fac[i-1]*i
#print(fac)
"""

def solve(prev, solved):
    global tot
    x = prev+1
    unsolved = M-solved # previous unsolved and solved
    now = solved+1
    #print(f"x = {x}")
    #print(f"now = {now}")
    while x <= (N-1)-unsolved+1:
        for y in range(N):
            if (not(y in y_chosen[1:solved+1])) and (not(y-x in rgt_up[1:solved+1])) and (not(y+x in rgt_dn[1:solved+1])):
                y_chosen[now] = y
                rgt_up[now] = y-x
                rgt_dn[now] = y+x
                #print(f"tot = {tot}")
                if now < M:
                    #print(f"{now} < {M}")
                    solve(x, now)
                else:
                    tot += 1
        #print(f"x = {x}")
        x += 1

if M > N:
    print(0)
elif M == 0:
    print(1)
else:
    y_chosen = [-1]
    rgt_up = [-1]
    rgt_dn = [-1]
    for _ in range(M):
        y_chosen.append(0)
        rgt_up.append(0)
        rgt_dn.append(0)
    tot = 0
    x = 0
    now = 1
    while x <= (N-1)-M+1:
        for y in range(N):
            y_chosen[1] = y
            rgt_up[1] = y-x
            rgt_dn[1] = y+x
            if now < M:
                solve(x, 1)
            else:
                tot += 1
        x += 1
    print(tot)
    