"""
Maximum Depth of Binary Tree
LeetCode 104

Approach: Recursive DFS
Time: O(n) — Visit every node once.
Space: O(h) — Recursion stack.
Brute: O(n) — BFS level-by-level counting with a queue.
"""

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
