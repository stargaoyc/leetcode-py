#
# @lc app=leetcode.cn id=763 lang=python3
#
# [763] 划分字母区间
#

# @lc code=start
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        dict1 = {}
        for i, ch in enumerate(s):
            dict1[ch] = i
        index = 0
        last = -1
        res = []
        for i, ch in enumerate(s):
            index = max(index, dict1[ch])
            if i == index:
                res.append(i - last)
                last = i
        return res


# @lc code=end
