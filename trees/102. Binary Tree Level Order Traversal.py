# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        def bfs(node ,  level):
            if len(ans) -1 < level:
                ans.append([node.val])
            else:
                ans[level].append(node.val)
            
            if node.left:
                bfs(node.left , level + 1)
            if node.right:
                bfs(node.right, level + 1)
        
        ans = []
        if root == None:
            return []
        temp = root

        bfs(temp ,  0)
        return ans