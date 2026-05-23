T = int(input())
N = int(input())
A = []
for _ in range(N):
    A.append(list(map(int, input().split())))
# store line sum
x_tot = []
y_tot = []
for x in range(N):
    x_tot.append(-1)
#assert len(x_tot) == N
for y in range(N):
    y_tot.append(-1)
#assert len(y_tot) == N

rgt_up_tot = []
rgt_dn_tot = []
n = N-1 # bruhh
# rgt_up_tot
for _ in range(2*N):
    rgt_up_tot.append(-1)
#assert len(rgt_up_tot) == 2*(N)
# rgt_dn_tot
for _ in range(2*N):
    rgt_dn_tot.append(-1)
#assert len(rgt_dn_tot) == 2*(N)

for _ in range(T):
    X, Y = map(int, input().split())
    b = 0
    # x_tot
    if x_tot[X] == -1:
        x_tot[X] = 0
        for y in range(N):
            x_tot[X] += A[X][y]
    b += x_tot[X]
    # y_tot
    if y_tot[Y] == -1:
        y_tot[Y] = 0
        for x in range(N):
            y_tot[Y] += A[x][Y]
    b += y_tot[Y]
    # rgt_up_tot
    id = (n-(Y-X))
    if rgt_up_tot[id] == -1:
        rgt_up_tot[id] = 0
        for i in range(0, min(N-X, N-Y)):
            rgt_up_tot[id] += A[X+i][Y+i]
        for i in range(0, min(X+1, Y+1)):
            rgt_up_tot[id] += A[X-i][Y-i]
        rgt_up_tot[id] -= A[X][Y]
    b += rgt_up_tot[id]
    # rgt_dn_tot
    id = (Y+X)
    if rgt_dn_tot[id] == -1:
        rgt_dn_tot[id] = 0
        for i in range(0, min(N-X, Y+1)):
            rgt_dn_tot[id] += A[X+i][Y-i]
        for i in range(0, min(X+1, N-Y)):
            rgt_dn_tot[id] += A[X-i][Y+i]
        rgt_dn_tot[id] -= A[X][Y]
    b += rgt_dn_tot[id]
    b -= 3*A[X][Y]
    print(b)
    
del x_tot, y_tot, rgt_up_tot, rgt_dn_tot
