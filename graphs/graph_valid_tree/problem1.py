"""
==========================================
  Graph Valid Tree (LeetCode 261)
==========================================

Difficulty: Medium
URL: https://leetcode.com/problems/graph-valid-tree/

------------------------------------------
 Problem Description
------------------------------------------

You have a graph of n nodes labeled from 0 to n - 1. You are given an integer n and a list of edges where edges[i] = [a_i, b_i] indicates that there is an undirected edge between nodes a_i and b_i in the graph.

Return true if the edges of the given graph make up a valid tree, and false otherwise.



Example 1:

 [Image: https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0261.Graph%20Valid%20Tree/images/tree1-graph.jpg]

Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
Output: true

Example 2:

 [Image: https://fastly.jsdelivr.net/gh/doocs/leetcode@main/solution/0200-0299/0261.Graph%20Valid%20Tree/images/tree2-graph.jpg]

Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
Output: false



Constraints:


- 1 <= n <= 2000

- 0 <= edges.length <= 5000

- edges[i].length == 2

- 0 <= a_i, b_i < n

- a_i != b_i

- There are no self-loops or repeated edges.
"""
