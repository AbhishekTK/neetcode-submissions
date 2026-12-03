class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pm = {i:[] for i in range(numCourses)}
        for c,p in prerequisites:
            pm[c].append(p)
        v = set()

        def dfs(c):
            if c in v:
                return False
            if pm[c]==[]:
                return True
            v.add(c)
            for p in pm[c]:
                if not dfs(pre):
                    return False
            v.remove(c)
            pm[c] = []
            return True
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True