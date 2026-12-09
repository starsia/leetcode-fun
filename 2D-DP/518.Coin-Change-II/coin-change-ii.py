class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # have an array the size of amount, split by the 
        # smallest denomination
        
        # rows would be the types of coins
        # the property of overlapping subproblems
        # is here because the same smaller problems recur
        # optimal substructure means overall optimal 
        # solution can be built from optimal solutions
        # to smaller subproblems
        
        # invariant is that dp[i][j] must represent the 
        # number of combinations that sum to exactly j.
        
        coins.sort()
        cols = amount

        arr = [[0] * (cols + 1) for _ in range(len(coins) + 1)]

        for i in range(len(coins) + 1):
            arr[i][0] = 1 

        for i in range(1, len(coins) + 1):
            for j in range(1, cols + 1):
                without_coin = arr[i - 1][j]
                with_coin = 0
                if j - coins[i - 1] >= 0:
                    with_coin = arr[i][j - coins[i - 1]]
                arr[i][j] = without_coin + with_coin

        return arr[len(coins)][cols]
