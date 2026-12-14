class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        
        if total % 2 != 0:
            return False
            
        half = total // 2
        
        dp = [False] * (half + 1)
        dp[0] = True
        
        for num in nums:
            for i in range(half, num - 1, -1):
                # the moment that there is one way 
                # we return True
                dp[i] = dp[i] or dp[i - num]
            
                    
        
        return dp[-1]
