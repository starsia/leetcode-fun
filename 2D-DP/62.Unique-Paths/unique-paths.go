func uniquePaths(m int, n int) int {
    
    memo := make([][]int, m)
    
    for i := 0; i < m; i ++ {
        memo[i] = make([]int, n)
    }

    var dfs func(x int, y int) int 
    
    dfs = func(x int, y int) int {
        if x >= n || y >= m {
            return 0
        }
        
        if x == n - 1 && y == m - 1 {
            return 1
        }
        
        if memo[y][x] != 0 {
            return memo[y][x]
        } else {
            res := dfs(x + 1, y) + dfs(x, y + 1)
            memo[y][x] = res
            return res
        }
    }
    
    
    return dfs(0,0)
}
