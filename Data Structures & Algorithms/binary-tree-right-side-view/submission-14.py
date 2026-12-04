# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        r = []
        q = deque([root])
        while q:
            rs = None
            ql = len(q)
            for i in range(ql):
                n = q.popleft()
                if n:
                    rs = n
                    q.append(n.left)
                    q.append(n.right)
            if rs:
                r.append(rs.val)
        return res