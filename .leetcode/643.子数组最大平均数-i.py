#
# @lc app=leetcode.cn id=643 lang=python3
#
# [643] 子数组最大平均数 I
#
# https://leetcode.cn/problems/maximum-average-subarray-i/description/
#
# algorithms
# Easy (44.05%)
# Likes:    410
# Dislikes: 0
# Total Accepted:    198.2K
# Total Submissions: 449.7K
# Testcase Example:  '[1,12,-5,-6,50,3]\n4'
#
# 给你一个由 n 个元素组成的整数数组 nums 和一个整数 k 。
# 
# 请你找出平均数最大且 长度为 k 的连续子数组，并输出该最大平均数。
# 
# 任何误差小于 10^-5 的答案都将被视为正确答案。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [1,12,-5,-6,50,3], k = 4
# 输出：12.75
# 解释：最大平均数 (12-5-6+50)/4 = 51/4 = 12.75
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [5], k = 1
# 输出：5.00000
# 
# 
# 
# 
# 提示：
# 
# 
# n == nums.length
# 1 <= k <= n <= 10^5
# -10^4 <= nums[i] <= 10^4
# 
# 
#

# @lc code=start
from typing import List
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        n = len(nums)
        window_sum= 0
        # 入： 先 统计第一个窗口的和
        for i in range(k):
            window_sum += nums[i]
        #更新： 初始化最大值为第一个窗口的平均值
        max_average = window_sum / k
        # 出：滑动窗口：从第 k 个元素开始，逐个元素滑动窗口，更新最大值
        for i in range(k,n):
            window_sum += nums[i] - nums[i-k]
            current_average = window_sum / k
            max_average = max(max_average, current_average)
        return max_average
    # 时间复杂度：O(n)
    # 空间复杂度：O(1)
print(Solution().findMaxAverage([1,12,-5,-6,50,3], k=4))  # 输出：12.75
print(Solution().findMaxAverage([5], k=1))  # 输出：5.0
#灵神思路： 滑动窗口三步走 入--更新--出 
#根据题意写好更新窗口条件 入即统计第一个窗口  更新即初始化最大值 出即滑动窗口更新最大值
            
            
# @lc code=end

