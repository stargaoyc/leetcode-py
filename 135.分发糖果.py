#
# @lc app=leetcode.cn id=135 lang=python3
#
# [135] 分发糖果
#

# @lc code=start
class Solution:
    def candy(self, ratings: List[int]) -> int:
        length = len(ratings)
        candys = [1] * length
        for i in range(1, length):
            if ratings[i] > ratings[i -1 ]:
                candys[i] = candys[i - 1] + 1
        for i in range(length-2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candys[i] = max(candys[i], candys[i+1] +1)
        return sum(candys)
# @lc code=end

