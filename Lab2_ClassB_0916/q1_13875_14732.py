n = int(input())
S = []
for _ in range(n):
    S.append(input())
for s in S:
    rs = s[::-1]
    print("Yes" if s == rs else "No")
