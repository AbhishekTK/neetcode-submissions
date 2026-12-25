func maxSumMinProduct(nums []int) int {
	MOD:= int64(1e9+7)
	var rec func(l,r int) int64
	rec = func(l,r int) int64{
		if l>r{
			return 0
		}
		minIdx := l
		var totalSum int64 = 0
		for i:=l;i<=r;i++{
			totalSum += int64(nums[i])
			if nums[i]<nums[minIdx]{
				minIdx = i
			}
		}
		cur := totalSum*int64(nums[minIdx])
		left:= rec(l,minIdx-1)
		right:= rec(minIdx+1,r)
		if left>cur{
			cur= left
		}
		if right> cur{
			cur = right

		}
		return cur
	}
	return int(rec(0,len(nums)-1)%MOD)
}
