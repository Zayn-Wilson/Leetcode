#
# @lc app=leetcode.cn id=867 lang=python3
#
# [867] 转置矩阵
#
# https://leetcode.cn/problems/transpose-matrix/description/
#
# algorithms
# Easy (69.03%)
# Likes:    294
# Dislikes: 0
# Total Accepted:    134.7K
# Total Submissions: 195.2K
# Testcase Example:  '[[1,2,3],[4,5,6],[7,8,9]]'
#
# 给你一个二维整数数组 matrix， 返回 matrix 的 转置矩阵 。
# 
# 矩阵的 转置 是指将矩阵的主对角线翻转，交换矩阵的行索引与列索引。
# 
# 
# 
# 
# 
# 示例 1：
# 
# 
# 输入：matrix = [[1,2,3],[4,5,6],[7,8,9]]
# 输出：[[1,4,7],[2,5,8],[3,6,9]]
# 
# 
# 示例 2：
# 
# 
# 输入：matrix = [[1,2,3],[4,5,6]]
# 输出：[[1,4],[2,5],[3,6]]
# 
# 
# 
# 
# 提示：
# 
# 
# m == matrix.length
# n == matrix[i].length
# 1 
# 1 
# -10^9 
# 
# 
#

# @lc code=start
from typing import List
class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        """
        将给定的二维整数数组 matrix 转置为其转置矩阵。
        转置矩阵是通过交换原矩阵的行和列得到的。
        :param matrix: 输入的二维整数数组
        :return: 转置后的二维整数数组
        """
        # 使用列表推导式和 zip 函数来转置矩阵
        return [ list(row) for row in zip(*matrix)]
    

print(Solution().transpose([[1,2,3],[4,5,6],[7,8,9]]))
print(Solution().transpose([[1,2,3],[4,5,6]]))
print(Solution().transpose([[1,2],[3,4],[5,6]]))
# 时间复杂度：O(mn)，其中 m 是矩阵的行数，n 是矩阵的列数。需要遍历矩阵中的每个元素。
# 空间复杂度：O(mn)，用于存储转置后的矩阵。
    
        
# @lc code=end
# 

