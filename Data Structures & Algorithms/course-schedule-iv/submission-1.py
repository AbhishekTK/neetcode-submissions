class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        m = [[]*numCourses ]
        for u,v in prerequisites:
            m[v].append(u)
            for c,cp in m:
                if v in cp:
                    m[v].append(m[c])
        
        r = []

        
        for uj,vj in queries:
            if uj in m[vj]:
                r.append("True")
            else:
                r.append("False")

        return r