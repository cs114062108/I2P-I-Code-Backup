def count(inStr: str)->dict:
    #Write your code here
    S = inStr.lower().split()
    D = {}
    for s in S:
        D[s] = D.get(s, 0) + 1
    return D

print(sorted(count(input()).items()))
