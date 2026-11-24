# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        output = 0
        count = 0

        def inOrder(root):
            nonlocal output
            nonlocal count

            if not root:
                return None

            if inOrder(root.left):
                return True 

            count = count + 1
            
            if count == k:
                output = root.val
                return True
            
            return inOrder(root.right)

        inOrder(root)
        return output
