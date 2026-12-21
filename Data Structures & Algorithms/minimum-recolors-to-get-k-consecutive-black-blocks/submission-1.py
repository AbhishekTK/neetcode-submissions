class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        m = k
        for i in range(n-k+1):
            mm = 0
            for j in range(i,i+k):
                if blocks[j]=='W':
                    mm+=1
            m = min(mm,m)
        return m
                
