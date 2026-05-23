# p.81 16/20
def solve(R, Q, N):
    M = R + Q
    if M > N:
        print(0)
        return
    if M == 0:
        print(1)
        return
    if M == 1:
        print(N**2)
        return
    
    tot = 0
    y_used = [0] * N
    rgt_up = [0] * (2*N-1)
    rgt_dn = [0] * (2*N-1)
    usedR = 0
    usedQ = 0
    
    def count(prev, solved, RQ):
        nonlocal tot, usedR, usedQ
        x = prev+1
        now = solved+1
        unsolved = M-solved
        
        for y in range(N):
            if usedQ < Q and RQ == 1 and y_used[y] == 0 and rgt_up[(N-1)-(y-x)] == 0 and rgt_dn[y+x] == 0: # queen
                usedQ += 1
                y_used[y] = 1
                rgt_up[(N-1)-(y-x)] = 1
                rgt_dn[y+x] = 1
                if now < M:
                    if usedQ < Q:
                        count(x, now, 1)
                    if usedR < R:
                        count(x, now, 2)
                else:
                    tot += (N-1)-x+1
                usedQ -= 1
                y_used[y] = 0
                rgt_up[(N-1)-(y-x)] = 0
                rgt_dn[y+x] = 0
            
            if usedR < R and RQ == 2 and y_used[y] == 0 and rgt_up[(N-1)-(y-x)] != 1 and rgt_dn[y+x] != 1: # rook
                usedR += 1
                y_used[y] = 2
                rgt_up[(N-1)-(y-x)] = 2
                rgt_dn[y+x] = 2
                if now < M:
                    if usedQ < Q:
                        count(x, now, 1)
                    if usedR < R:
                        count(x, now, 2)
                else:
                    tot += (N-1)-x+1
                usedR -= 1
                y_used[y] = 0
                rgt_up[(N-1)-(y-x)] = 0
                rgt_dn[y+x] = 0
                
        if x < (N-1)-unsolved+1:
            if usedQ < Q:
                count(x, solved, 1)
            if usedR < R:
                count(x, solved, 2)
                
    x = 0
    now = 1
    for y in range(N):
        if usedQ < Q:
            usedQ += 1
            y_used[y] = 1
            rgt_up[(N-1)-(y-x)] = 1
            rgt_dn[y+x] = 1
            if now < M:
                if usedQ < Q:
                    count(x, now, 1)
                if usedR < R:
                    count(x, now, 2)
            else:
                tot += (N-1)-x+1
            usedQ -= 1
            y_used[y] = 0
            rgt_up[(N-1)-(y-x)] = 0
            rgt_dn[y+x] = 0
        
        if usedR < R:
            usedR += 1
            y_used[y] = 2
            rgt_up[(N-1)-(y-x)] = 2
            rgt_dn[y+x] = 2
            if now < M:
                if usedQ < Q:
                    count(x, now, 1)
                if usedR < R:
                    count(x, now, 2)
            else:
                tot += (N-1)-x+1
            usedR -= 1
            y_used[y] = 0
            rgt_up[(N-1)-(y-x)] = 0
            rgt_dn[y+x] = 0
            
    print(tot)
    
R, Q, N = map(int, input().split())
#assert not((R == 1 and Q != 1) or (R != 1 and Q == 1))
#assert not(R != 1 and Q == 1)
solve(R, Q, N)
