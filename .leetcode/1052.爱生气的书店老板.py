#
# @lc app=leetcode.cn id=1052 lang=python3
#
# [1052] 爱生气的书店老板
#
# https://leetcode.cn/problems/grumpy-bookstore-owner/description/
#
# algorithms
# Medium (60.59%)
# Likes:    398
# Dislikes: 0
# Total Accepted:    116.9K
# Total Submissions: 192.8K
# Testcase Example:  '[1,0,1,2,1,1,7,5]\n[0,1,0,1,0,1,0,1]\n3'
#
# 有一个书店老板，他的书店开了 n 分钟。每分钟都有一些顾客进入这家商店。给定一个长度为 n 的整数数组 customers ，其中
# customers[i] 是在第 i 分钟开始时进入商店的顾客数量，所有这些顾客在第 i 分钟结束后离开。
# 
# 在某些分钟内，书店老板会生气。 如果书店老板在第 i 分钟生气，那么 grumpy[i] = 1，否则 grumpy[i] = 0。
# 
# 当书店老板生气时，那一分钟的顾客就会不满意，若老板不生气则顾客是满意的。
# 
# 书店老板知道一个秘密技巧，能抑制自己的情绪，可以让自己连续 minutes 分钟不生气，但却只能使用一次。
# 
# 请你返回 这一天营业下来，最多有多少客户能够感到满意 。
# 
# 
# 示例 1：
# 
# 
# 输入：customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3
# 输出：16
# 解释：书店老板在最后 3 分钟保持冷静。
# 感到满意的最大客户数量 = 1 + 1 + 1 + 1 + 7 + 5 = 16.
# 
# 
# 示例 2：
# 
# 
# 输入：customers = [1], grumpy = [0], minutes = 1
# 输出：1
# 
# 
# 
# 提示：
# 
# 
# n == customers.length == grumpy.length
# 1 <= minutes <= n <= 2 * 10^4
# 0 <= customers[i] <= 1000
# grumpy[i] == 0 or 1
# 
# 
#
from typing import List 
# @lc code=start
class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        """
        计算在一天营业时间内，书店老板可以使多少顾客感到满意。
        :param customers: 每分钟进入商店的顾客数量
        :param grumpy: 书店老板在每分钟是否生气的状态
        :param minutes: 书店老板使用秘密技巧的持续时间
        :return: 书店老板在使用秘密技巧后可以使的最大顾客数量
        """
        initial_satisfied = 0 # 记录初始状态下（老板不生气），顾客自然满意的总数
        max_extra_satisfied = 0  # 记录 通过使用秘密技巧 额外增加的满意顾客数的最大值
        current_window_satisfaction=0 # 当前滑动窗口（长度为minutes）的满意顾客数的最大值
        # 第一轮循环 目的是 计算老板本来不生气的满意顾客数（initial_satisfied）
        for i in range(len(customers)):
            if grumpy[i]==0:# 判断当前分钟i 是否生气 这里是 不生气 即 grumpy[i]==0
                initial_satisfied += customers[i] # 如果老板不生气，则该分钟的顾客数  增加  即 initial_satisfied +=customers[i]
            else:#如果老板生气
                if i < minutes: #如果老板生气且当前分钟在minutes范围内  则 将该分钟的顾客数 加入到当前滑动窗口中。表示如果秘密技巧用在这段时间内，可以额外让这些顾客满意。
                    current_window_satisfaction += customers[i]
        max_extra_satisfied = current_window_satisfaction #表示  初始的滑动窗口内 额外满意的顾客数
        #第二轮循环 使用滑窗口 窗口大小为 minutes
        for i in range(minutes,len(customers)):
            current_window_satisfaction += customers[i] * grumpy[i] #窗口右移一格 增加新进入窗口的分钟的额外满意顾客数  只有老板生气时才计数
            current_window_satisfaction -= customers[i-minutes]*grumpy[i-minutes]#减去  窗口左边移出分钟的额外满意顾客数 （customers[i-minutes]*grumpy[i-minutes]
            max_extra_satisfied = max(max_extra_satisfied,current_window_satisfaction)#更新 max_extra_satisfied，记录滑动窗口内额外满意顾客数的最大值。
        return initial_satisfied + max_extra_satisfied
print(Solution().maxSatisfied([1,0,1,2,1,1,7,5],[0,1,0,1,0,1,0,1],3))  # 16
print(Solution().maxSatisfied([1],[0],1))  # 1


            

# @lc code=end