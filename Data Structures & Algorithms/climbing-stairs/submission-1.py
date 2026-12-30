class Solution:
    def climbStairs(self, n: int) -> int:
        # Memoization
        cache = {}

        def dfs(total: int) -> int:
            # Base case
            if total == n:
                return 1

            if total > n:
                return 0

            # Check cache
            if total in cache:
                return cache[total]

            # Build cache
            cache[total] = dfs(total + 1) + dfs(total + 2)
            # Return cache
            return cache[total]
        
        return dfs(0)

        # Time: O(n)
        # Space: O(n)
        