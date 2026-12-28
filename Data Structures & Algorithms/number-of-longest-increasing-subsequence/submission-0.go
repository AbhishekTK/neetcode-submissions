func findNumberOfLIS(nums []int) int {
	n:= len(nums)
	dp := make([][2]int, n)
	for i := range dp{
		dp[i] = [2]int{-1,-1}
	}        
	var dfs func(i int)
	dfs = func(i int){
		if dp[i][0] != -1 {
			return
		}
		maxLen,maxCnt := 1,1
		for j := i+1;j<n;j++{
			if nums[j]>nums[i]{
				dfs(j)
				length,count := dp[j][0],dp[j][1]
				if 1+length>maxLen{
					maxLen = 1+length
					maxCnt = count
				} else if 1+length == maxLen{
					maxCnt +=count
				}

			}
		}
		dp[i] = [2]int{maxLen,maxCnt}
	}
	lenLIS,res := 0,0
	for i:=0;i<n;i++{
		dfs(i)
		maxLen,maxCnt := dp[i][0],dp[i][1]
		if maxLen>lenLIS{
			lenLIS = maxLen
			res = maxCnt
		}else if maxLen == lenLIS{
			res+=maxCnt
		}

	}

	return res
}
