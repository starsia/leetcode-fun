class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        # dp list instantiated with -1 holding largest possible paths
        # dfs from every point that is -1 
        row = len(matrix)
        col = len(matrix[0])
        output = 1
        
        dir = [[1,0], [-1,0], [0,1], [0,-1]]
        dp = [[-1] * len(matrix[0]) for _ in range(len(matrix))]
        
        def dfs(y, x):
            if dp[y][x] != -1:
                return dp[y][x]

            most = 1

            for i, j in dir:
                dx = i + x
                dy = j + y
                
                if 0 <= dx < col and 0 <= dy < row and matrix[y][x] < matrix[dy][dx]:
                    most = max(most, dfs(dy, dx) + 1)
                    dp[y][x] = most

            nonlocal output
            output = max(output, matrix[y][x])

            return most
        
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                output = max(output, dfs(i, j))
                
        return output
