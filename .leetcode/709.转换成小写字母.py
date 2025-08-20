#
# @lc app=leetcode.cn id=709 lang=python3
#
# [709] 转换成小写字母
#
# https://leetcode.cn/problems/to-lower-case/description/
#
# algorithms
# Easy (76.48%)
# Likes:    263
# Dislikes: 0
# Total Accepted:    190.4K
# Total Submissions: 248.9K
# Testcase Example:  '"Hello"'
#
# 给你一个字符串 s ，将该字符串中的大写字母转换成相同的小写字母，返回新的字符串。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：s = "Hello"
# 输出："hello"
# 
# 
# 示例 2：
# 
# 
# 输入：s = "here"
# 输出："here"
# 
# 
# 示例 3：
# 
# 
# 输入：s = "LOVELY"
# 输出："lovely"
# 
# 
# 
# 
# 提示：
# 
# 
# 1 
# s 由 ASCII 字符集中的可打印字符组成
# 
# 
#

# @lc code=start
#法一
class Solution:
    def toLowerCase(self, s: str) -> str:
         #return s.lower()

            #法 二
         res=[]
         for ch in s:
              #判断是否为大写字母（ASCII 65-90）
              if 65<=ord(ch)<=90:
                   '''
                   ord(ch) 返回字符的ASCII码，65到90对应大写字母 'A' 到 'Z
                   # 解释 append(ch)、append(chr(ord(ch)+32)) 和 "".join(res) 的作用：

# append(ch)
# 作用是将字符 ch 添加到列表 res 的末尾。
# 这里 res 是一个字符列表，append 用于逐个收集转换后的字符。

# append(chr(ord(ch)+32))
# 先用 ord(ch) 获取字符 ch 的 ASCII 码值，
# 然后加 32 得到对应小写字母的 ASCII 码，
# 再用 chr() 将 ASCII 码转换回字符，
# 最后用 append 添加到列表 res 中。

# "".join(res)
# 将列表 res 中的所有字符连接成一个字符串，
# "" 表示用空字符串作为连接符，
# 这样把字符列表合并成最终的字符串结果。
                   '''
                   #转换为小写字母 （ASCII +32）
                   res.append(chr(ord(ch)+32))
              else:
                   res.append(ch)
         return "".join(res)
                   
              
        


# @lc code=end

