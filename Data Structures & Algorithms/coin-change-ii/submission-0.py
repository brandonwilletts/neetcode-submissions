class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}

        # Use index pointer to restrict what coins to be used (prevent duplicates)
        def dfs(i: int, total: int) -> int:
            # Base cases
            if total == amount:
                return 1
            if total > amount:
                return 0
            if i == len(coins): # No more coin denominations
                return 0

            # Check cache
            if (i, total) in cache:
                return cache[(i, total)]

            # Recurse
            cache[(i, total)] = (
                dfs(i, total + coins[i]) + # Take coin
                dfs(i + 1, total) # Don't take coin
            )

            return cache[(i, total)]
        
        return dfs(0, 0)

        # Time: O(m * n)
        # Space: O(m * n)
            