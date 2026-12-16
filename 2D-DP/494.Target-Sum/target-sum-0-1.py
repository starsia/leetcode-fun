class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        # let p be positive numbers
        # let n be negative numbers
        # p - n = target
        # p + n = sum
        # 2p = target + sum
        # p = (target + sum) / 2
        
        total = sum(nums)
        
        if (total + target) % 2 != 0:
            return 0

        if target > total:
            return 0 

        if target < -total:
            return 0
        p = (target + total) // 2
         
        dp = [0] * (p + 1)
        dp[0] = 1
        
        for num in nums:
            for i in range(p, num -1, -1):
                dp[i] += dp[i - num]
                
        return dp[p]
        
