class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        start, end = len(word1), len(word2)
        dp = [[0] * (start + 1) for _ in range(end + 1)]
        #    "" h o r s e
        # "" 1  1 1 1 1 1
        # r  0  
        # o  0
        # s  0
        # 
        # 
        count = float('inf')
        
        for i in range(end + 1):
            dp[i][0] = i
        
        for j in range(start + 1):
            dp[0][j] = j # start can complete with empty string 
        
        
        for i in range(1, end + 1):
            for j in range(1, start + 1):
                if word1[j - 1] == word2[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                    
                else:
                    replace = 1 + dp[i - 1][j - 1]
                    add = 1 + dp[i][j - 1] # add 
                    delete = 1 + dp[i - 1][j]
                    dp[i][j] = min(replace, add, delete)
    
        return dp[end][start]
