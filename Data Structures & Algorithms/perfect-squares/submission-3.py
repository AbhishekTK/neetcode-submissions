class Solution:
    def numSquares(self, n: int) -> int:
        m={}
        def dfs(t):
            if t==0:
                return 0
            if t in m:
                return m[t]
            r = t
            for i in range(1,t+1):
                if i*i>t:
                    break
                r = min(r,1+dfs(t-i*i))
            m[t] = r
            return r
        return dfs(n)
            