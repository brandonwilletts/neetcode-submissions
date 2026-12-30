class Solution:
    def jump(self, nums: List[int]) -> int:
        # Memoization
        n = len(nums)
        cache = {}

        def dfs(i: int) -> int:
            # Base cases
            if i == (n - 1):
                return 0

            if i > (n - 1) or nums[i] == 0:
                return math.inf

            # Check cache
            if i in cache:
                return cache[i]

            # Build cache
            cache[i] = math.inf

            for j in range(i + 1, i + nums[i] + 1):
                cache[i] = min(cache[i], 1 + dfs(j))

            # Return cache
            return cache[i]

        return dfs(0)

        # Time: O(n^2)
        # Space: O(n)
        