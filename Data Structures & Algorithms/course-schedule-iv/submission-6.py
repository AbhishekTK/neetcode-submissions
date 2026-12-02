class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        # m = [[] for _ in range(numCourses)]
        adj = defaultdict(list)

        for u,v in prerequisites:
            adj[v].append(u)
        def dfs(crs):
            if crs not in prereqMap:
                prereqMap[crs] = set()
                for prereq in adj[crs]:
                    prereqMap[crs]|=dfs(prereq)
                prereqMap[crs].add(crs)
            return prereqMap[crs]
        prereqMap = {}
        for crs in range(numCourses):
            dfs(crs)
        r = []
        for uj,vj in queries:
            r.append(uj in prereqMap[uv])

        return r