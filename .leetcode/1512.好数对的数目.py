#
# @lc app=leetcode.cn id=1512 lang=python3
#
# [1512] 好数对的数目
#
# https://leetcode.cn/problems/number-of-good-pairs/description/
#
# algorithms
# Easy (83.09%)
# Likes:    230
# Dislikes: 0
# Total Accepted:    148.9K
# Total Submissions: 179.2K
# Testcase Example:  '[1,2,3,1,1,3]'
#
# 给你一个整数数组 nums 。
# 
# 如果一组数字 (i,j) 满足 nums[i] == nums[j] 且 i < j ，就可以认为这是一组 好数对 。
# 
# 返回好数对的数目。
# 
# 
# 
# 示例 1：
# 
# 输入：nums = [1,2,3,1,1,3]
# 输出：4
# 解释：有 4 组好数对，分别是 (0,3), (0,4), (3,4), (2,5) ，下标从 0 开始
# 
# 
# 示例 2：
# 
# 输入：nums = [1,1,1,1]
# 输出：6
# 解释：数组中的每组数字都是好数对
# 
# 示例 3：
# 
# 输入：nums = [1,2,3]
# 输出：0
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= nums.length <= 100
# 1 <= nums[i] <= 100
# 
# 
#

# @lc code=start
from typing  import List
class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        res=0
        n=len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i]==nums[j] and i<j:
                     res+=1
        return res
print(Solution().numIdenticalPairs([1,2,3,1,1,3]))
# 输出：4
# 解释：有 4 组好数对，分别是 (0,3), (0,4), (3,4), (2,5) ，下标从 0 开始
print(Solution().numIdenticalPairs([1,1,1,1]))
print(Solution().numIdenticalPairs([1,2,3]))
# for j in range(i+1, n): 这里 j 从 i+1 开始，到 n-1 结束，保证了 j > i，即只遍历 i 之后的元素。
# 这样可以避免重复计算和保证 i < j，符合题目要求的“好数对”条件。

# for j in range(i+1):
# 这里 j 从 0 到 i，即遍历的是 i 之前和包括 i 的元素。
# 这样会导致 j <= i，不满足 i < j 的条件，也会重复计算之前的元素对
        
# @lc code=end

