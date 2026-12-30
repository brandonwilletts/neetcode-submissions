class Solution:
    def rob(self, nums: List[int]) -> int:
        # Memoization
        cache = {}
        max_amt = 0

        def dfs(i: int) -> int:
            # Base case
            if i >= len(nums):
                return 0

            # Check cache
            if i in cache:
                return cache[i]

            # Build cache
            cache[i] = nums[i]

            for j in range(i + 2, len(nums)):
                cache[i] = max(cache[i], nums[i] + dfs(j))

            # Return cache
            return cache[i]

        for i in range(len(nums)):
            max_amt = max(max_amt, dfs(i))

        return max_amt

        # Time: O(n)
        # Space: O(n)
