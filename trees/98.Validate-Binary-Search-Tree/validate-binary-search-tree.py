# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        def treeAndMaxMin(node) -> (int, int, bool):
            #base case
            if not node:
                return (float("inf"), float("-inf"), True)
            left_min, left_max, left_valid = treeAndMaxMin(node.left)
            
            if not left_valid:
                return (0,0,False)

            right_min, right_max, right_valid = treeAndMaxMin(node.right)
            
            if not right_valid:
                return (0,0,False)
            
            valid = (left_valid and right_valid and left_max < node.val and right_min > node.val)
            
            minimum = min(left_min, node.val, right_min)
            maximum = max(left_max, node.val, right_max)
                
            return (minimum, maximum, valid)
        
        return treeAndMaxMin(root)[2]
