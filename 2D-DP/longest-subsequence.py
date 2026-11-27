class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        arr = [[-1] * len(text1) for _ in range(len(text2))]
        ## text1 is col (right)
        ## text2 is row (down)
        def dfs(x, y):
            if x >= len(text1) or y >= len(text2):
                return 0
            
            if arr[y][x] != -1:
                return arr[y][x]

            if text1[x] == text2[y]:
                arr[y][x] = 1 + dfs(x + 1, y + 1)
            else:
                arr[y][x] = max(dfs(x + 1, y), dfs(x, y + 1))
            
            return arr[y][x]

        return dfs(0,0)
