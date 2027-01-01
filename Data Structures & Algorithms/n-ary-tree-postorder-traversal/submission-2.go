/**
 * Definition for a Node.
 * type Node struct {
 *     Val int
 *     Children []*Node
 * }
 */

func postorder(root *Node) []int {
	res:= []int{}
	if root ==nil{
		return res
	}
	type pair struct{
		node *Node
		visited bool
	}
	stack := []pair{{root,false}}
	for len(stack)>0 {
		p := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if p.visited{
			res = append(res,p.node.Val)
		}else{
			stack = append(stack, pair{p.node,true})
			for i:=len(p.node.Children)-1;i>=0;i--{
				stack = append(stack,pair{p.node.Children[i],false})
			}
		}
	}
	return res
}
