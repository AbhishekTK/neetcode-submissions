type SegmentTree struct {
	n int
	tree [][2]int
}
func NewSegmentTree(n int,nums []int) *SegmentTree{
	st:= &SegmentTree{n:n}
	for (st.n & (st.n -1))!=0{
		st.n++
	}
	st.build(n,nums)
	return st
}
func (st *SegmentTree) build(n int, nums []int){
	st.tree = make([][2]int, 2*st.n)
	for i :=range st.tree{
		st.tree[i] = [2]int{-1,math.MaxInt64}
	}
	for i:=0;i<n;i++{
		st.tree[st.n+i] = [2]int{i,nums[i]}
	}
	for i:= st.n -1;i>0;i--{
		st.tree[i] = st.merge(st.tree[i<<1],st.tree[i<<1|1])
	}
}
func (st *SegmentTree) merge(a,b [2]int) [2]int{
	if a[1]<b[1]{
		return a
	}
	return b
}
func (st *SegmentTree) query(l,r int) int{
	res:= [2]int{-1,math.MaxInt64}
	l += st.n
	r += st.n+1
	for l<r{
		if l&1==1{
			res = st.merge(res,st.tree[l])
			l++
		}
		if r&1==1{
			r--
			res = st.merge(res,st.tree[r])
		}
		l>>=1
		r>>=1
	}
	return res[0]
}
func maxSumMinProduct(nums []int) int {
	MOD := 1_000_000_007
	segTree := NewSegmentTree(len(nums),nums)
	prefixSum := make([]int, len(nums)+1)
	for i:= 0;i<len(nums);i++{
		prefixSum[i+1] = prefixSum[i]+nums[i]
	}
	var rec func(l,r int) int
	rec = func(l,r int) int{
		if l>r {
			return 0
		}
		minIdx := segTree.query(l,r)
		totalSum := prefixSum[r+1] - prefixSum[l]
		cur := totalSum*nums[minIdx]
		left:= rec(l,minIdx-1)
		right:= rec(minIdx+1,r)
		return max(cur,max(left,right))

	}
	return rec(0,len(nums)-1)%MOD

}
