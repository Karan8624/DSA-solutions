"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        created  = {}
        def cloning(node):

            if node in created:
                return created[node]
            
            newNode = Node(node.val)
            created[node] = newNode

            for n in node.neighbors:
                newNode.neighbors.append(cloning(n))

            return newNode
        if not node:
            return None

        return cloning(node) 


                

