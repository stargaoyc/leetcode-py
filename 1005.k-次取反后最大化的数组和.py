#
# @lc app=leetcode.cn id=1005 lang=python3
#
# [1005] K 次取反后最大化的数组和
#

# @lc code=start
class Solution:
    def largestSumAfterKNegations(self, nums: List[int], k: int) -> int:
        length = len(nums)
        nums.sort(key=abs, reverse=True)
        for i in range(length - 1):
            if nums[i] < 0 and k > 0:
                k -= 1
                nums[i] = -nums[i]
        if k % 2 == 1:
            nums[length - 1] = -nums[length - 1]
        return sum(nums)


# @lc code=end
