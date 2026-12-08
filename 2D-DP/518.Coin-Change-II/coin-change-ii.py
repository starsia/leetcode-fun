class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        coins.sort()
        cols = math.floor(amount / coins[0])

        arr = [[None] * (cols + 1) for _ in range(len(coins) + 1)]

        arr[0] = [0] * (cols + 1)

        for i in range(len(coins) + 1):
            arr[i][0] = 1 


        for i in range(1, len(coins) + 1):
            for j in range(1, cols + 1)
                with_coin = 
        print(arr)


