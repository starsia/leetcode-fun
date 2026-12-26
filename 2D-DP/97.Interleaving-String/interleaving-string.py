class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        
        # s2 is across
        # s1 is down
        dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
        dp[0][0] = True # since two empty strings can form an empty string
        for j in range(1, len(s2) + 1):
            # first row means we're ONLY using characters from s2.
            dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]

        for i in range(1, len(s1) + 1):
            dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]

        print(dp)
        
        for i in range(1, len(s1) + 1):
            for j in range(1, len(s2) + 1):
                # use -1 because s1/s2/s3 are zero based, while dp is 1 based

                # dp[i][j] uses i and j characters from s1 and s2 
                # to get there, we need to check if adding the next one from
                # each will get us there
                take2 = dp[i][j - 1] and s2[j - 1] == s3[i + j - 1]
                take1 = dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]

                dp[i][j] = take2 or take1

        return dp[len(s1)][len(s2)]
