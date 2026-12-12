/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */
 
func preorderTraversal(root *TreeNode) []int {
    r := []int{}
	s := []*TreeNode{}
	c := root
	for c!= nil || len(s)>0{
		if c!=nil{
			r = append(r,c.Val)
			s = append(s,c.Right)
			c = c.Left
		}else{
			c = s[len(s)-1]
			s = s[:len(s)-1]
		}
	}
	return r
}
