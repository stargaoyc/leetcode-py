#
# @lc app=leetcode.cn id=134 lang=python3
#
# [134] 加油站
#

# @lc code=start
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        total_sum = 0
        sum = 0
        length = len(gas)
        for i in range(length):
            sum += gas[i] - cost[i]
            total_sum += gas[i] - cost[i]
            if sum < 0:
                start = i + 1
                sum = 0
        if total_sum < 0:
            return -1
        return start


# @lc code=end
