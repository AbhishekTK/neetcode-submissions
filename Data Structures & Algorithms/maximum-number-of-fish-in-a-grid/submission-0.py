class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        M,N = len(grid), len(grid[0])
        v = [[False]*N for _ in range(M)]

        def dfs(r,c):
            if r<0 or c<0 or r>=M or c>=N or grid[r][c]==0 or v[r][c]:
                return 0
            v[r][c] = True
            return (grid[r][c] + dfs(r+1,c) + dfs(r,c+1) + dfs(r-1,c) + dfs(r,c-1))
        m = 0
        for r in range(M):
            for c in range(N):
                if grid[r][c]>0 and not v[r][c]:
                    m = max(m,dfs(r,c))
        return m