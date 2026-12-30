# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        nodes = []
        def trav(node):
 
            if node.left:
                trav(node.left)
            if len(nodes) == k:
                return
            nodes.append(node.val)
            if node.right:
                trav(node.right)
        
        temp = root
        trav(temp)
        return nodes[k-1]        
