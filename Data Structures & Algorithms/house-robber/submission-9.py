class Solution:
    def rob(self, nums: List[int]) -> int:
        # Memoization
        cache = {}

        def dfs(i: int) -> int:
            # Base case
            if i >= len(nums):
                return 0

            # Check cache
            if i in cache:
                return cache[i]

            # Build cache
            cache[i] = max(dfs(i + 1), nums[i] + dfs(i + 2))

            # Return cache
            return cache[i]

        return dfs(0)

        # Time: O(n)
        # Space: O(n)
