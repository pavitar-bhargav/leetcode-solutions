class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        ways = [0] * (amount + 1)
        ways[0] = 1 
        for coin in coins:
            for curr in range(coin, amount + 1):
                ways[curr] += ways[curr - coin]
        return ways[amount]