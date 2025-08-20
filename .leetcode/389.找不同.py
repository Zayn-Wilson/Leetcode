#
# @lc app=leetcode.cn id=389 lang=python3
#
# [389] 找不同
#
# https://leetcode.cn/problems/find-the-difference/description/
#
# algorithms
# Easy (63.67%)
# Likes:    524
# Dislikes: 0
# Total Accepted:    249.2K
# Total Submissions: 391.7K
# Testcase Example:  '"abcd"\n"abcde"'
#
# 给定两个字符串 s 和 t ，它们只包含小写字母。
# 
# 字符串 t 由字符串 s 随机重排，然后在随机位置添加一个字母。
# 
# 请找出在 t 中被添加的字母。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：s = "abcd", t = "abcde"
# 输出："e"
# 解释：'e' 是那个被添加的字母。
# 
# 
# 示例 2：
# 
# 
# 输入：s = "", t = "y"
# 输出："y"
# 
# 
# 
# 
# 提示：
# 
# 
# 0 <= s.length <= 1000
# t.length == s.length + 1
# s 和 t 只包含小写字母
# 
# 
#

# @lc code=start
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        c = 0
        for cs in s : c^=ord(cs)
        for ct in t : c^=ord(ct) # ord is ASCII value
        return chr(c)  #chr = convert ASCII into character
    
print(Solution().findTheDifference("abcd", "abcde"))
print(Solution().findTheDifference("", "y"))        
# @lc code=end

