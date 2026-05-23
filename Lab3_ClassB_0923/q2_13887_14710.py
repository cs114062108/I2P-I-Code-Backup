def count(inStr: str)->dict:
    #Write your code here
    S = inStr
    S = S.replace(".", "").replace(",", "").replace("-", "")
    S = S.replace("'", " '").lower()
    D = {}
    for s in S.split():
        D[s] = D.get(s, 0) + 1
    return D

print(sorted(count(input()).items()))
