class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        
        if total%2 != 0 or len(nums)%2!=0:
            return False
            
        half = total/2
        
        dp = [False] * (half + 1)
        dp[0] = True
        
        for num in nums:
            for i in range(1, half + 1):
                # the moment that there is one way 
                # we return True
                if dp[i - nums] >= 0:
                    dp[]
        
        print(total)
        
