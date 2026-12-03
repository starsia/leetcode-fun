func numIslands(grid [][]byte) int {
    if len(grid) == 0 {
        return 0
    }
    // m is row
    m := len(grid)
    // n is cols
    n := len(grid[0])
    // we amend the grid inplace to minimise operations
    output := 0
    
    // direction slice
    dir := [][]int{{1,0},{-1,0},{0,1},{0,-1}}
    // nested for loop
    
    
    for y := 0 ; y < m; y++ {
        for x := 0; x < n; x++ {
            if grid[y][x] != '1' {
                continue
            }
            output += 1
            grid[y][x] = '0'

            stack := [][]int{{y, x}}
            for len(stack) > 0 {
                elem := stack[len(stack)-1]
                stack = stack[:len(stack)-1]

                for _, d := range dir {
                    r := elem[0] + d[0]
                    c := elem[1] + d[1]
                    if 0 <= r && r < m && 0 <= c && c < n && grid[r][c] == '1' {
                        grid[r][c] = '0'
                        stack = append(stack, []int{r,c})
                    }
                }
            }
        }
    }
    
    
    return output 
    
    
}
