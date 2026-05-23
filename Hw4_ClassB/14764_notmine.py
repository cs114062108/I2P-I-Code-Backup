#14764
def solve(M,N):
    if M > N:
        return 0
    ans = 0
    recorded_y = [0] * N
    recorded_y_d1 = [0] * (2*N-1)
    recorded_y_d2 = [0] * (2*N-1)
    
    def counting(cnt, x):
        nonlocal ans
        if cnt == M:
            ans += 1
            return
        
        if x==N:
            return
            
        if cnt + (N-x) < M:
            return
            
        counting(cnt, x+1)
        
        for y in range(N):
            if recorded_y[y] == 0 and recorded_y_d1[y+x]==0 and recorded_y_d2[y-x+N-1]==0:
                cnt += 1
                recorded_y[y] = 1
                recorded_y_d1[y+x] = 1
                recorded_y_d2[y-x+N-1] = 1
                counting(cnt, x+1)
                cnt -= 1
                recorded_y[y] = 0
                recorded_y_d1[y+x] = 0
                recorded_y_d2[y-x+N-1] = 0
        
    
    counting(0,0)    
    return ans
    
    
if __name__ == "__main__":
    M,N = map(int, input().split())
    print(solve(M,N))