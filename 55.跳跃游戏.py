#
# @lc app=leetcode.cn id=55 lang=python3
#
# [55] 跳跃游戏
#

# @lc code=start
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        length = len(nums)
        if length <= 1:
            return True
        cover = 0
        i = 0
        while i <= cover:
            cover = max(cover, i + nums[i])
            i += 1
            if cover >= length - 1:
                return True
        return False


# @lc code=end
