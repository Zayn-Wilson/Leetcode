#
# @lc app=leetcode.cn id=2236 lang=python3
#
# [2236] 判断根结点是否等于子结点之和
#
# https://leetcode.cn/problems/root-equals-sum-of-children/description/
#
# algorithms
# Easy (81.91%)
# Likes:    121
# Dislikes: 0
# Total Accepted:    101.4K
# Total Submissions: 123.8K
# Testcase Example:  '[10,4,6]'
#
# 给你一个 二叉树 的根结点 root，该二叉树由恰好 3 个结点组成：根结点、左子结点和右子结点。
# 
# 如果根结点值等于两个子结点值之和，返回 true ，否则返回 false 。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：root = [10,4,6]
# 输出：true
# 解释：根结点、左子结点和右子结点的值分别是 10 、4 和 6 。
# 由于 10 等于 4 + 6 ，因此返回 true 。
# 
# 
# 示例 2：
# 
# 
# 输入：root = [5,3,1]
# 输出：false
# 解释：根结点、左子结点和右子结点的值分别是 5 、3 和 1 。
# 由于 5 不等于 3 + 1 ，因此返回 false 。
# 
# 
# 
# 
# 提示：
# 
# 
# 树只包含根结点、左子结点和右子结点
# -100 <= Node.val <= 100
# 
# 
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    from typing import Optional
    def checkTree(self, root: Optional[TreeNode]) -> bool:
        # 检查根结点的值是否等于左子结点和右子结点的值之和
        return root.val == root.left.val + root.right.val
    def checkTree2(self, root: Optional[TreeNode]) -> bool:
        # 另一种写法，直接返回判断结果
        return root.val == sum([root.left.val, root.right.val])
    def checkTree3(self, root: Optional[TreeNode]) -> bool:
        # 另一种写法，使用 lambda 函数
        return root.val == (lambda x, y: x + y)(root.left.val, root.right.val)
print(Solution().checkTree(TreeNode(10, TreeNode(4), TreeNode(6))))  # True
print(Solution().checkTree(TreeNode(5, TreeNode(3), TreeNode(1))))  # False
    


        
# @lc code=end

