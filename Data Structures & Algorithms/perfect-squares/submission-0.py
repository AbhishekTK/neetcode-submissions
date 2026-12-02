class Solution:
    def numSquares(self, n: int) -> int:
        def dfs(t):
            if t==0:
                return 0
            r = t
            for i in range(1,t):
                if i*i>t:
                    break
                r = min(r,1+dfs(t-i*i))
            return r
        return dfs(n)
            