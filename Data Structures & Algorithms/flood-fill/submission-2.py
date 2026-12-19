class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        oc = image[sr][sc]
        if oc==color:
            return image
        
        d = [[1,0],[0,1],[-1,0],[0,-1]]
        M,N = len(image),len(image[0])
        def dfs(r,c):
            if r <0 or c<0 or r>=M or c>=N or image[r][c]!=oc:
                return
            
            image[r][c]=color
            
            for dr,dc in d:
                dfs(r+dr,c+dc)
        dfs(sr,sc)
        return image
        