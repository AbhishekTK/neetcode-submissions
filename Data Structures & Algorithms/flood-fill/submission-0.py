class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if image[sr][sc]==color:
            return image
        
        oc = image[sr][sc]
        d = [[1,0],[0,1],[-1,0],[0,-1]]
        M,N = len(image),len(image[0])
        def dfs(r,c):
            if min(r,c) <0 or r>=M or c>=N:
                return
            if image[r][c]==oc:
                image[r][c]=color
            
            for dr,dc in d:
                dfs(r+dr,c+dc)
        dfs(sr,sc)
        return image
        