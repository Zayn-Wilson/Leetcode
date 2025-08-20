#
# @lc app=leetcode.cn id=2235 lang=python3
#
# [2235] 两整数相加
#
# https://leetcode.cn/problems/add-two-integers/description/
#
# algorithms
# Easy (76.06%)
# Likes:    357
# Dislikes: 0
# Total Accepted:    175.1K
# Total Submissions: 230.2K
# Testcase Example:  '12\n5'
#
# 给你两个整数 num1 和 num2，返回这两个整数的和。
# 
# 
# 示例 1：
# 
# 
# 输入：num1 = 12, num2 = 5
# 输出：17
# 解释：num1 是 12，num2 是 5 ，它们的和是 12 + 5 = 17 ，因此返回 17 。
# 
# 
# 示例 2：
# 
# 
# 输入：num1 = -10, num2 = 4
# 输出：-6
# 解释：num1 + num2 = -6 ，因此返回 -6 。
# 
# 
# 
# 
# 提示：
# 
# 
# -100 <= num1, num2 <= 100
# 
# 
#

# @lc code=start
class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1+num2
    
#同
class Solution:
    def sum(self, num1, num2):
        return num1+num2
#:int num1: int 这是参数的类型注解，表示参数 num1 的类型是 int。写在函数参数列表里  
#->int 返回值类型注释 表示函数返回值的类型是 int。写在函数定义的括号后面，冒号前面
# @lc code=end

