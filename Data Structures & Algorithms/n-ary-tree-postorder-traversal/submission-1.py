"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        res = []
        def r(node):
            if node == None:
                return None
            for c in node.children:
                r(c)
            res.append(node.val)
            # return
        r(root)
        return res