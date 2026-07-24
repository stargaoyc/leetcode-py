#
# @lc app=leetcode.cn id=968 lang=python3
#
# [968] 监控二叉树
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        # 0: 未被监控
        # 1：有摄像头
        # 2：被监控
        result = [0]
        if self.traversal(root, result) == 0:
            result[0] += 1
        return result[0]

    
    def traversal(self, cur: TreeNode, result: List[int]) -> int:
        if cur == None:
            return 2
        left = self.traversal(cur.left, result)
        right = self.traversal(cur.right, result)

        if left == 2 and right == 2:
            return 0
        if left == 0 or right == 0:
            result[0] += 1
            return 1
        if left == 1 or right == 1:
            return 2
# @lc code=end

