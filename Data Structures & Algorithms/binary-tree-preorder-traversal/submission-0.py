# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        q = [root]
        r = []
        while q:
            n = q.pop()
            r.append(n.val)
            if n.left:

                q.append(n.left)
            if n.right:
                q.append(n.right)
        return r