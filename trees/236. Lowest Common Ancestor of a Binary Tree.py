# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def trav(node , n , ansc):
            if not node:
                return False
            

            ansc.append(node)

            if node == n:
                return True
            
            if trav(node.left, n, ansc) or trav(node.right, n, ansc):
                return True
            
            ansc.pop()
            return False
            
        
        temp = root
        path1 = []
        trav(temp , p , path1)
        path2 = [] 
        trav(temp , q , path2)

        
        ans = root
        for a, b in zip(path1, path2):
            if a == b:
                ans = a
            else:
                break
        return ans