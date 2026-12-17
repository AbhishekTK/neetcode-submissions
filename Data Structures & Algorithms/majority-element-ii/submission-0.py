class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        r=[]
        for k in c:
            if c[k]> len(nums)//3:
                r.append(k)
        return r
        