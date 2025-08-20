#
# @lc app=leetcode.cn id=263 lang=python3
#
# [263] 丑数
#
# https://leetcode.cn/problems/ugly-number/description/
#
# algorithms
# Easy (50.30%)
# Likes:    491
# Dislikes: 0
# Total Accepted:    221.8K
# Total Submissions: 441K
# Testcase Example:  '6'
#
# 丑数 就是只包含质因数 2、3 和 5 的 正 整数。
# 
# 给你一个整数 n ，请你判断 n 是否为 丑数 。如果是，返回 true ；否则，返回 false 。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：n = 6
# 输出：true
# 解释：6 = 2 × 3
# 
# 示例 2：
# 
# 
# 输入：n = 1
# 输出：true
# 解释：1 没有质因数。
# 
# 示例 3：
# 
# 
# 输入：n = 14
# 输出：false
# 解释：14 不是丑数，因为它包含了另外一个质因数 7 。
# 
# 
# 
# 
# 提示：
# 
# 
# -2^31 <= n <= 2^31 - 1
# 
# 
#

# @lc code=start
class Solution:
    def isUgly(self, n: int) -> bool:
        """
        判断一个整数 n 是否为丑数（只包含质因数 2、3 和 5 的正整数）。
        
        :param n: 待判断的整数
        :return: 如果 n 是丑数返回 True，否则返回 False
        """
        if n <= 0:
            return False
        for i in [2,3,5]:
            while n % i == 0:
                n //= i
        return n == 1
print(Solution().isUgly(6))
print(Solution().isUgly(1))
print(Solution().isUgly(14))
print(Solution().isUgly(21))
        
        
# @lc code=end

