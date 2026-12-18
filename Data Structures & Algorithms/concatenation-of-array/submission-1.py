class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        r = [0]*(n*2)
        for i in range(n):
            r[i] = r[i+n] = nums[i]
        return r

