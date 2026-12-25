func maxSumMinProduct(nums []int) int {
	res:= int64(0)
	MOD := int64(1000000007)
	for i:= 0;i<len(nums);i++{
		totalSum:=int64(0)
		mini := int64(math.MaxInt64)
		for j:=i;j<len(nums);j++{
			if int64(nums[j])<mini{
				mini = int64(nums[j])
			}
			totalSum += int64(nums[j])
			cur:= (mini*totalSum)%MOD
			if cur>res{
				res = cur
			}
		}
	}
	return int(res)
}
