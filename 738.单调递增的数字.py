#
# @lc app=leetcode.cn id=738 lang=python3
#
# [738] 单调递增的数字
#

# @lc code=start
class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        strnum = str(n)
        length = len(strnum)
        flag = length
        for i in range(length - 1, 0, -1):
            if strnum[i - 1] > strnum[i]:
                flag = i
                strnum = strnum[: i - 1] + str(int(strnum[i - 1]) - 1) + strnum[i:]
        for i in range(flag, length):
            strnum = strnum[:i] + "9" + strnum[i + 1 :]

        return int(strnum)


# @lc code=end
