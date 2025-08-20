#
# @lc app=leetcode.cn id=231 lang=python3
#
# [231] 2 的幂
#
# https://leetcode.cn/problems/power-of-two/description/
#
# algorithms
# Easy (49.73%)
# Likes:    756
# Dislikes: 0
# Total Accepted:    397.3K
# Total Submissions: 799K
# Testcase Example:  '1'
#
# 给你一个整数 n，请你判断该整数是否是 2 的幂次方。如果是，返回 true ；否则，返回 false 。
# 
# 如果存在一个整数 x 使得 n == 2^x ，则认为 n 是 2 的幂次方。
# 
# 示例 1：
# 
# 
# 输入：n = 1
# 输出：true
# 解释：2^0 = 1
# 
# 
# 示例 2：
# 
# 
# 输入：n = 16
# 输出：true
# 解释：2^4 = 16
# 
# 
# 示例 3：
# 
# 
# 输入：n = 3
# 输出：false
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
# 
# 进阶：你能够不使用循环/递归解决此问题吗？
# 
#

# @lc code=start
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        while n > 0:
            if  n==1:
                return True
            if n % 2 != 0:
                return False
            else:
                n //= 2
        return True
    
print(Solution().isPowerOfTwo(6))
print(Solution().isPowerOfTwo(3))
print(Solution().isPowerOfTwo(2))
print(Solution().isPowerOfTwo(1))
print(Solution().isPowerOfTwo(16))

# @lc code=end

