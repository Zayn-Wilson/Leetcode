#
# @lc app=leetcode.cn id=2379 lang=python3
#
# [2379] 得到 K 个黑块的最少涂色次数
#
# https://leetcode.cn/problems/minimum-recolors-to-get-k-consecutive-black-blocks/description/
#
# algorithms
# Easy (64.05%)
# Likes:    167
# Dislikes: 0
# Total Accepted:    66.5K
# Total Submissions: 103.8K
# Testcase Example:  '"WBBWWBBWBW"\n7'
#
# 给你一个长度为 n 下标从 0 开始的字符串 blocks ，blocks[i] 要么是 'W' 要么是 'B' ，表示第 i 块的颜色。字符 'W' 和
# 'B' 分别表示白色和黑色。
# 
# 给你一个整数 k ，表示想要 连续 黑色块的数目。
# 
# 每一次操作中，你可以选择一个白色块将它 涂成 黑色块。
# 
# 请你返回至少出现 一次 连续 k 个黑色块的 最少 操作次数。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：blocks = "WBBWWBBWBW", k = 7
# 输出：3
# 解释：
# 一种得到 7 个连续黑色块的方法是把第 0 ，3 和 4 个块涂成黑色。
# 得到 blocks = "BBBBBBBWBW" 。
# 可以证明无法用少于 3 次操作得到 7 个连续的黑块。
# 所以我们返回 3 。
# 
# 
# 示例 2：
# 
# 
# 输入：blocks = "WBWBBBW", k = 2
# 输出：0
# 解释：
# 不需要任何操作，因为已经有 2 个连续的黑块。
# 所以我们返回 0 。
# 
# 
# 
# 
# 提示：
# 
# 
# n == blocks.length
# 1 <= n <= 100
# blocks[i] 要么是 'W' ，要么是 'B' 。
# 1 <= k <= n
# 
# 
#

# @lc code=start
class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        min_ops = float('inf')
        left = 0
        flips = 0          # 当前窗口内 W 的个数（需要涂黑的次数）

        for right in range(n):
            # 1️⃣ 入窗口：遇到 'W' 就增加一次涂色
            if blocks[right] == 'W':
                flips += 1
                print(left,right,flips)
            # 2️⃣ 更新答案：窗口长度 == k 时，记录最小涂色次数
            if right - left + 1 == k:
                min_ops = min(min_ops, flips)
                print(left,right,min_ops)
            # 3️⃣ 出窗口：窗口长度超过 k 时，左端滑出
            if right - left + 1 >= k:
                if blocks[left] == 'W':
                    flips -= 1
                left += 1

        return min_ops if min_ops != float('inf') else 0
print(Solution().minimumRecolors("WBBWWBBWBW", 7))  # 输出: 3
print(Solution().minimumRecolors("WBWBBBW", 2))      # 输出: 0
print(Solution().minimumRecolors("WBBWWBBWBW", 3))  # 输出: 1
        
        
# @lc code=end

