class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # init: dp[i] = minimum number of coins needed to make amount i.
        dp = []
        for i in range(amount + 1):
            dp.append(float('inf'))
        # Base Case: to make amount 0 need 0 coins
        dp[0] = 0

        # Calculate the minimum number of coins for each amount.
        for i in range(1, amount + 1):         # Start from amount 1 and work up to the target amount.
            for coin in coins: # Try every available coin denomination.
                if coin <= i: # Only use the coin if it does not exceed the current amount.
                    # Compare two options:
                    # 1. dp[i]: the current best solution.
                    # 2. 1 + dp[i - coin]: take one coin and use the best solution for the remaining amount.
                    dp[i] = min(dp[i], 1 + dp[i - coin])

        # If the target amount is still infinity, it is impossible to make the exact amount.
        if dp[amount] == float('inf'):
            return -1

        return dp[amount] # Return the minimum number of coins needed.
        