# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        def dfs(node ,  level):
            if len(ans) -1 < level:
                ans.append(node.val)
            else:
                ans[level] = node.val
            
            if node.left:
                dfs(node.left , level + 1)
            if node.right:
                dfs(node.right, level + 1)

        ans  = []
        temp = root
        dfs(temp ,  0)


        return ans