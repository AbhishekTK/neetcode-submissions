class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        m = [[]*(numCourses+1) ]
        for u,v in prerequisites:
            m[v].append(u)
            for i in range(len(m)):
                if v in m[i]:
                    m[v].append(m[i])
        
        r = []

        
        for uj,vj in queries:
            if uj in m[vj]:
                r.append("True")
            else:
                r.append("False")

        return r