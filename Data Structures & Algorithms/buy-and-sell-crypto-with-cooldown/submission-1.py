class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Memoization
        cache = {}

        def dfs(i: int, buying: bool) -> int:
            # Base Case
            if i >= len(prices):
                return 0

            # Check cache
            if (i, buying) in cache:
                return cache[(i, buying)]

            # Both paths
            cooldown = dfs(i + 1, buying)

            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                cache[(i, buying)] = max(buy, cooldown)
            
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                cache[(i, buying)] = max(sell, cooldown)

            return cache[(i, buying)]

        return dfs(0, True)

        # Time: O(n)
        # Space: O(n)

