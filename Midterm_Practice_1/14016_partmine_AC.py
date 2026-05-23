T = int(input())
N = int(input())
A = []
for _ in range(N):
    A.append(list(map(int, input().split())))
# store line sum
x_tot = []
y_tot = []
for x in range(N):
    x_tot.append(0)
    for y in range(N):
        x_tot[x] += A[x][y]
#assert len(x_tot) == N
for y in range(N):
    y_tot.append(0)
    for x in range(N):
        y_tot[y] += A[x][y]
#assert len(y_tot) == N

rgt_up_tot = []
rgt_dn_tot = []
n = N-1 # bruhh
# rgt_up_tot
X, Y = 0, n
#counter = 0
for id in range(0, (2*n)+1, 2):
    #counter += 1; print(f"line27 counter = {counter}")
    #print(id, N-(Y-X))
    #assert id == n-(Y-X)
    rgt_up_tot.append(0)
    rgt_up_tot.append(0)
    for i in range(0, min(N-X, N-Y)):
        rgt_up_tot[id] += A[X+i][Y+i]
    for i in range(0, min(X+1, Y+1)):
        rgt_up_tot[id] += A[X-i][Y-i]
    rgt_up_tot[id] -= A[X][Y]
    """
    for i in range(-N, N+1):
        if 0<=(X+i)<N and 0<=(Y+i)<N:
            rgt_up_tot[id] += A[X+i][Y+i]
    """
    X += 1; Y -= 1
X, Y = 0, n-1
#counter = 0
for id in range(1, (2*n-1)+1, 2):
    #counter += 1; print(f"line38 counter = {counter}")
    #print(id, N-(Y-X))
    #assert id == n-(Y-X)
    for i in range(0, min(N-X, N-Y)):
        rgt_up_tot[id] += A[X+i][Y+i]
    for i in range(0, min(X+1, Y+1)):
        rgt_up_tot[id] += A[X-i][Y-i]
    rgt_up_tot[id] -= A[X][Y]
    """
    for i in range(-N, N+1):
        if 0<=(X+i)<N and 0<=(Y+i)<N:
            rgt_up_tot[id] += A[X+i][Y+i]
    """
    X += 1; Y -= 1
#assert len(rgt_up_tot) == 2*(N)
# rgt_dn_tot
X, Y = 0, 0
for id in range(0, (2*n)+1, 2):
    #assert id == Y+X
    rgt_dn_tot.append(0)
    rgt_dn_tot.append(0)
    for i in range(0, min(N-X, Y+1)):
        rgt_dn_tot[id] += A[X+i][Y-i]
    for i in range(0, min(X+1, N-Y)):
        rgt_dn_tot[id] += A[X-i][Y+i]
    rgt_dn_tot[id] -= A[X][Y]
    """
    for i in range(-N, N+1):
        if 0<=(X+i)<N and 0<=(Y-i)<N:
            rgt_dn_tot[id] += A[X+i][Y-i]
    """
    X += 1; Y += 1
X, Y = 0, 1
for id in range(1, (2*n-1)+1, 2):
    #assert id == Y+X
    for i in range(0, min(N-X, Y+1)):
        rgt_dn_tot[id] += A[X+i][Y-i]
    for i in range(0, min(X+1, N-Y)):
        rgt_dn_tot[id] += A[X-i][Y+i]
    rgt_dn_tot[id] -= A[X][Y]
    """
    for i in range(-N, N+1):
        if 0<=(X+i)<N and 0<=(Y-i)<N:
            rgt_dn_tot[id] += A[X+i][Y-i]
    """
    X += 1; Y += 1
#assert len(rgt_dn_tot) == 2*(N)

for _ in range(T):
    X, Y = map(int, input().split())
    b = 0
    b += x_tot[X]
    b += y_tot[Y]
    b += rgt_up_tot[(n-(Y-X))]
    b += rgt_dn_tot[(Y+X)]
    b -= 3*A[X][Y]
    print(b)
    
del x_tot, y_tot, rgt_up_tot, rgt_dn_tot

"""
for _ in range(T):
    b = 0
    for j in range(N):
        b += A[X][j]
    for i in range(N):
        b += A[i][Y]
    for i in range(-N, N+1):
        if 0<=(X+i)<N and 0<=(Y+i)<N:
            b += A[X+i][Y+i]
        if 0<=(X+i)<N and 0<=(Y-i)<N:
            b += A[X+i][Y-i]
    b -= 3*A[X][Y]
"""
"""
    b -= A[X][Y]
    for i in range(0, min(N-X, N-Y)):
        b += A[X+i][Y+i]
    for i in range(0, min(X+1, Y+1)):
        b += A[X-i][Y-i]
    for i in range(0, min(N-X, Y+1)):
        b += A[X+i][Y-i]
    for i in range(0, min(X+1, N-Y)):
        b += A[X-i][Y+i]
    b -= 4*A[X][Y]
    print(b)
"""