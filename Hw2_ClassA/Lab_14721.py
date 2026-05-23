s = input()
l1, l2, r1, r2 = map(int, input().split())
if l1 == r1 and l2 == r2:
    print(s)
else:
    print(s[:l1] + s[r1:r2+1] + s[l2+1:r1] + s[l1:l2+1] + s[r2+1:])
