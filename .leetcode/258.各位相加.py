#
# @lc app=leetcode.cn id=258 lang=python3
#
# [258] 各位相加
#
# https://leetcode.cn/problems/add-digits/description/
#
# algorithms
# Easy (70.07%)
# Likes:    737
# Dislikes: 0
# Total Accepted:    239.5K
# Total Submissions: 341.8K
# Testcase Example:  '38'
#
# 给定一个非负整数 num，反复将各个位上的数字相加，直到结果为一位数。返回这个结果。
# 
# 
# 
# 示例 1:
# 
# 
# 输入: num = 38
# 输出: 2 
# 解释: 各位相加的过程为：
# 38 --> 3 + 8 --> 11
# 11 --> 1 + 1 --> 2
# 由于 2 是一位数，所以返回 2。
# 
# 
# 示例 2:
# 
# 
# 输入: num = 0
# 输出: 0
# 
# 
# 
# 提示：
# 
# 
# 0 <= num <= 2^31 - 1
# 
# 
# 
# 
# 进阶：你可以不使用循环或者递归，在 O(1) 时间复杂度内解决这个问题吗？
# 
#

# @lc code=start
class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        if num % 9 ==0:
            return 9
        else :
            return (num % 9)
'''
Digital root property: 
The digital root of a non-negative integer equals the remainder when divided by 9, 
except when the number is a multiple of 9 (and not zero), in which case the digital root is 9


'''
# @lc code=end

