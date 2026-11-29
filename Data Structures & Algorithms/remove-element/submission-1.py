class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        o = []

        c = 0
        for n in nums:
            if n==val:
                continue
            # else:
            o.append(n)
        for i in range(len(o)):
            nums[i] = o[i]
        return len(o)