class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        o = []

        c = 0
        for n in nums:
            if n==val:
                c+=1
            else:
                o.append(n)
        for i in range(c):
            o.append("_")
        return o