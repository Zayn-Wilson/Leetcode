#
# @lc app=leetcode.cn id=1470 lang=python3
#
# [1470] 重新排列数组
#
# https://leetcode.cn/problems/shuffle-the-array/description/
#
# algorithms
# Easy (83.25%)
# Likes:    227
# Dislikes: 0
# Total Accepted:    142.3K
# Total Submissions: 171K
# Testcase Example:  '[2,5,1,3,4,7]\n3'
#
# 给你一个数组 nums ，数组中有 2n 个元素，按 [x1,x2,...,xn,y1,y2,...,yn] 的格式排列。
# 
# 请你将数组按 [x1,y1,x2,y2,...,xn,yn] 格式重新排列，返回重排后的数组。
# 
# 
# 
# 示例 1：
# 
# 输入：nums = [2,5,1,3,4,7], n = 3
# 输出：[2,3,5,4,1,7] 
# 解释：由于 x1=2, x2=5, x3=1, y1=3, y2=4, y3=7 ，所以答案为 [2,3,5,4,1,7]
# 
# 
# 示例 2：
# 
# 输入：nums = [1,2,3,4,4,3,2,1], n = 4
# 输出：[1,4,2,3,3,2,4,1]
# 
# 
# 示例 3：
# 
# 输入：nums = [1,1,2,2], n = 2
# 输出：[1,2,1,2]
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= n <= 500
# nums.length == 2n
# 1 <= nums[i] <= 10^3
# 
# 
#
"""
        给定一个长度为 2n 的数组 nums，按 [x1,x2,...,xn,y1,y2,...,yn] 格式排列，
        将其重新排列为 [x1,y1,x2,y2,...,xn,yn] 格式并返回。

        :param nums: 输入数组，长度为 2n
        :param n: 数组中 x 和 y 的元素个数
        :return: 重排后的数组
"""
# @lc code=start
from typing import List
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:    
        res=[]
        for i in range(n):
            res.append (nums[i])
            res.append(nums[i+n])
        return res
print(Solution().shuffle([2,5,1,3,4,7],n=3))
print(Solution().shuffle([1,2,3,4,4,3,2,1],n=4))
print(Solution().shuffle([1,1,2,2],n=2))
     
# @lc code=end

