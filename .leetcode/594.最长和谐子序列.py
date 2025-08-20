#
# @lc app=leetcode.cn id=594 lang=python3
#
# [594] 最长和谐子序列
#
# https://leetcode.cn/problems/longest-harmonious-subsequence/description/
#
# algorithms
# Easy (58.58%)
# Likes:    443
# Dislikes: 0
# Total Accepted:    118.7K
# Total Submissions: 202.6K
# Testcase Example:  '[1,3,2,2,5,2,3,7]'
#
# 和谐数组是指一个数组里元素的最大值和最小值之间的差别 正好是 1 。
# 
# 给你一个整数数组 nums ，请你在所有可能的 子序列 中找到最长的和谐子序列的长度。
# 
# 数组的 子序列 是一个由数组派生出来的序列，它可以通过删除一些元素或不删除元素、且不改变其余元素的顺序而得到。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [1,3,2,2,5,2,3,7]
# 
# 输出：5
# 
# 解释：
# 
# 最长和谐子序列是 [3,2,2,2,3]。
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [1,2,3,4]
# 
# 输出：2
# 
# 解释：
# 
# 最长和谐子序列是 [1,2]，[2,3] 和 [3,4]，长度都为 2。
# 
# 
# 示例 3：
# 
# 
# 输入：nums = [1,1,1,1]
# 
# 输出：0
# 
# 解释：
# 
# 不存在和谐子序列。
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= nums.length <= 2 * 10^4
# -10^9 <= nums[i] <= 10^9
#  
# 
#

# @lc code=start
from typing import List
from collections import Counter
class Solution:
    def findLHS(self, nums: List[int]) -> int:
        count=Counter(nums)
        res =0
        for i in range(len(nums)):
            if nums[i]+1 in count:
                res = max(res,count[nums[i]]+count[nums[i]+1])
        return res

print(Solution().findLHS([1, 3,2,2,2,3,5,7]))
print(Solution().findLHS([1,3,2,4]))
print(Solution().findLHS([1,1,1,1]))


'''
其实 count[num[i]]就是数字 num[i]出现的次数 
即 本题 求解所需输出的长度
example about Counter(num)
from collections import Counter

nums = [1, 2, 2, 3, 3, 3]
count = Counter(nums)
print(count)  # Output: Counter({3: 3, 2: 2, 1: 1})
'''
"""
        题目背景：
        给定一个整数数组 nums，找出最长的和谐子序列的长度。
        和谐子序列定义为：子序列中最大值和最小值的差正好为1。

        题解思路：
        1. 统计数组中每个数字出现的次数，使用Counter可以快速得到频率字典。
           例如 nums = [1,3,2,2,5,2,3,7]，Counter(nums) = {2:3, 3:2, 1:1, 5:1, 7:1}
        2. 遍历频率字典中的每个数字 num，判断 num+1 是否也在字典中。
           这是因为和谐子序列的最大值和最小值差为1，只有相邻的数字对才可能组成和谐子序列。
        3. 如果 num+1 存在，则计算这两个数字出现次数的和 count[num] + count[num+1]。
           这个和即为以 num 和 num+1 组成的和谐子序列的长度。
        4. 在遍历过程中，记录所有可能的和谐子序列长度的最大值，即为答案。

        代码关键点解释：
        - 为什么用 nums[i] + 1 in count？
          因为 count 的键是数组中的数字，而不是索引。
          题目要求最大值和最小值差为1，所以我们要判断当前数字的“下一个数字”是否存在。
          例如当前数字是 2，我们要看 3 是否存在于数组中（即 count 中）。
          这里的 nums[i] + 1 表示数字的“下一个数字”，而不是索引。

        - 为什么用 res = max(res, count[nums[i]] + count[nums[i] + 1])？
          这是计算以 nums[i] 和 nums[i]+1 组成的和谐子序列长度。
          count[nums[i]] 是数字 nums[i] 出现的次数，
          count[nums[i] + 1] 是数字 nums[i]+1 出现的次数，
          两者相加即为包含这两个数字的最长和谐子序列长度。

        时间复杂度：O(n)，n为数组长度，主要是统计频率和遍历频率字典。
        空间复杂度：O(n)，用于存储频率字典。

        示例：
        输入：nums = [1,3,2,2,5,2,3,7]
        频率字典：{1:1, 2:3, 3:2, 5:1, 7:1}
        遍历：
          num=1，1+1=2存在，长度=1+3=4
          num=2，2+1=3存在，长度=3+2=5  ← 最大值
          num=3，3+1=4不存在，跳过
          num=5，5+1=6不存在，跳过
          num=7，7+1=8不存在，跳过
        返回最大值5

        """
# @lc code=end

