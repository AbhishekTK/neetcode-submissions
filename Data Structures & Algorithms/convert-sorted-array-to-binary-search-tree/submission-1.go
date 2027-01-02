func sortedArrayToBST(nums []int) *TreeNode {
	if len(nums) == 0{
		return nil

	}
	type item struct{
		node *TreeNode
		l,r int
	}
	root :=&TreeNode{Val:0}
	stack := []item{{root,0,len(nums)-1}}
	for len(stack)>0{
		curr:= stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		m:=(curr.l +curr.r)/2
		curr.node.Val = nums[m]
		if curr.l<= m-1{
			curr.node.Left = &TreeNode{Val:0}
			stack = append(stack,item{curr.node.Left,curr.l,m-1})
		}
		if m+1<=curr.r{
			curr.node.Right = &TreeNode{Val:0}
			stack = append(stack,item{curr.node.Right,m+1,curr.r})
		}
	}
	return root
}
