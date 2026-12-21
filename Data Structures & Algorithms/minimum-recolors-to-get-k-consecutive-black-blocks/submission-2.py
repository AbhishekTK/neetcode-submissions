class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        m = k
        mm =0 
        for i in range(n):
            if i>=k:
                if blocks[i-k]=='W':
                    mm-=1
                m = min(mm,m)
                
            if blocks[i] == 'W':
                mm+=1
        return m
                
