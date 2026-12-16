class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        z=o=0
        for t in range(len(nums)):
            tp= nums[t]
            nums[t]=2
            if tp<2:
                nums[o]=1
                o+=1
            if tp<1:
                nums[z]=0
                z+=1
