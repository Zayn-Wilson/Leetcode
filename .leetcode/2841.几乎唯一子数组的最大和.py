#
# @lc app=leetcode.cn id=2841 lang=python3
#
# [2841] 几乎唯一子数组的最大和
#
# https://leetcode.cn/problems/maximum-sum-of-almost-unique-subarray/description/
#
# algorithms
# Medium (45.83%)
# Likes:    76
# Dislikes: 0
# Total Accepted:    32.8K
# Total Submissions: 71.5K
# Testcase Example:  '[2,6,7,3,1,7]\n3\n4'
#
# 给你一个整数数组 nums 和两个正整数 m 和 k 。
# 
# 请你返回 nums 中长度为 k 的 几乎唯一 子数组的 最大和 ，如果不存在几乎唯一子数组，请你返回 0 。
# 
# 如果 nums 的一个子数组有至少 m 个互不相同的元素，我们称它是 几乎唯一 子数组。
# 
# 子数组指的是一个数组中一段连续 非空 的元素序列。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [2,6,7,3,1,7], m = 3, k = 4
# 输出：18
# 解释：总共有 3 个长度为 k = 4 的几乎唯一子数组。分别为 [2, 6, 7, 3] ，[6, 7, 3, 1] 和 [7, 3, 1, 7]
# 。这些子数组中，和最大的是 [2, 6, 7, 3] ，和为 18 。
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [5,9,9,2,4,5,4], m = 1, k = 3
# 输出：23
# 解释：总共有 5 个长度为 k = 3 的几乎唯一子数组。分别为 [5, 9, 9] ，[9, 9, 2] ，[9, 2, 4] ，[2, 4, 5] 和
# [4, 5, 4] 。这些子数组中，和最大的是 [5, 9, 9] ，和为 23 。
# 
# 
# 示例 3：
# 
# 
# 输入：nums = [1,2,1,2,1,2,1], m = 3, k = 3
# 输出：0
# 解释：输入数组中不存在长度为 k = 3 的子数组含有至少  m = 3 个互不相同元素的子数组。所以不存在几乎唯一子数组，最大和为 0 。
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= nums.length <= 2 * 10^4
# 1 <= m <= k <= nums.length
# 1 <= nums[i] <= 10^9
# 
# 
#

# @lc code=start
from typing import List
from collections import defaultdict

class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        n = len(nums)
        freq = defaultdict(int)
        window_sum = 0
        distinct_count = 0
        max_sum = 0
        left = 0
        for right in range(n):
            # 入窗口
            window_sum += nums[right]
            freq[nums[right]] += 1
            if freq[nums[right]] == 1:
                distinct_count += 1

            # 窗口大小超过 k，出窗口
            if right - left + 1 > k:
                freq[nums[left]] -= 1
                if freq[nums[left]] == 0:
                    distinct_count -= 1
                window_sum -= nums[left]
                left += 1

            # 窗口大小等于 k，更新答案
            if right - left + 1 == k and distinct_count >= m:
                max_sum = max(max_sum, window_sum)
        return max_sum
    

print(Solution().maxSum([2,6,7,3,1,7], 3, 4)) 
print(Solution().maxSum([5,9,9,2,4,5,4], 1, 3))  
print(Solution().maxSum([1,2,1,2,1,2,1], 3, 3)) 
print(Solution().maxSum([1,1,1,3], 2, 2))  # 4
        
# @lc code=end

