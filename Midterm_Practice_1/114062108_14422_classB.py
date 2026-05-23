T = int(input())
for _ in range(T):
    N = int(input())
    A = list(map(int, input().split()))
    s = A[0]
    ans = s
    for i in range(1, N):
        if s < 0: # add new value, and drop previous sum if negative
            s = A[i]
        else:
            s = s + A[i]
        if s > ans:
            ans = s
    print(ans)
