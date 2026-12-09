class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        r = 0
        def b(i,s):
            nonlocal r
            xorr = 0
            for n in s:
                xorr ^= n
            r+=xorr

            for j in range(i,len(nums)):
                s.append(nums[j])
                b(j+1,s)
                s.pop()
        b(0,[])
        return r