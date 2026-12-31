/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */

func postorderTraversal(root *TreeNode) []int {
    res := []int{}
	stack := []*TreeNode{}
	cur := root
	for cur!=null || len(stack)>0{
		if cur != nil{
			res = append(res, cur.Val)
			stack = append(stack,cur)
			cur = cur.Right
		}else {
			cur = stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			cur = cur.Left

		}

	}
	for i,j := 0, len(res)-1;i<j;i,j=i+1,j-1{
		res[i],res[j] = res[j],res[i]
	}
	return res
}
