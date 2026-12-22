class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        m = n + 1
        for i in range(n):
            cm = 0
            cs = 0
            for j in range(i,n):
                cs += nums[j]
                cm += 1
                if cs >= target:
                    m = min(m,cm)
        
        return m if m!= n+1 else 0