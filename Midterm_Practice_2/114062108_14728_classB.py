S = input()
k = int(input())
T = input()
n = len(S)
len_T = len(T)
if k < len(T) or len(S) < len(T):
    print("NO")
else:
    #T_set = set(T)
    T_cnt = {}
    for t in T:
        T_cnt[t] = T_cnt.get(t, 0) + 1
    for key, val in T_cnt.items():
            d = val - S.count(key)
            if d > 0: # T.count(key) > S.count(key)
                print("NO")
                break
    else:
        """
        (l, m, r) = (0, (n-0)//2, n)
        ind_len = n
        while ind_len >= k:
            s = S[l:m]
            len_l = m-l
            diff = 0
            for key, val in T_cnt.items():
                d = val - s.count(key)
                if d > 0: # T.count(key) > s.count(key)
                    diff += d
                    break
            sim_l = len_T - diff
        """
        #"""
        l = 0; r = k
        while r <= n:
            s = S[l:r]
            diff = 0
            for key, val in T_cnt.items():
                d = val - s.count(key)
                if d > 0: # T.count(key) > s.count(key)
                    diff += d
                    break
            else:
                print("YES")
                break
            if len_T - diff > 0:
                l += 1; r += 1
            else:
                if r+k <= n:
                    l += k; r += k 
                else:
                    l = n-k; r = n
        else:
            print("NO")
        #"""
