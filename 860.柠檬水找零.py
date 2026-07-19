#
# @lc app=leetcode.cn id=860 lang=python3
#
# [860] 柠檬水找零
#

# @lc code=start
class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        n = len(bills)
        num1 = 0
        num2 = 0
        for i in range(n):
            match bills[i]:
                case 5:
                    num1 +=1
                case 10:
                    if num1 == 0:
                        return False
                    num1 -= 1
                    num2 += 1
                case 20:
                    if num2 > 0:
                        num2 -= 1
                        if num1 > 0:
                            num1 -= 1
                        else:
                            return False
                    else:
                        if num1 >= 3:
                            num1 -= 3
                        else:
                            return False
        return True

# @lc code=end

