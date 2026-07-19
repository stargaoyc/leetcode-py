#
# @lc app=leetcode.cn id=45 lang=python3
#
# [45] 跳跃游戏 II
#

# @lc code=start
class Solution:
    def jump(self, nums: List[int]) -> int:
        length = len(nums)
        if length == 1:
            return 0
        res = 0
        cur = 0
        next = 0
        for i in range(length):
            next = max(next, i + nums[i])
            if i == cur:
                res += 1
                cur = next
                if next >= length - 1:
                    break
        return res


# @lc code=end
