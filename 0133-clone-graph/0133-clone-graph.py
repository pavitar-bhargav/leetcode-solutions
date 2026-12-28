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
        if node is None:
            return None

        ox = {}

        def clone(current_node):
            if current_node in ox:
                return ox[current_node]
            copy = Node(current_node.val)
            ox[current_node] = copy

            for neighbor in current_node.neighbors:
                cloned = clone(neighbor)
                copy.neighbors.append(cloned)
            return copy

        return clone(node)