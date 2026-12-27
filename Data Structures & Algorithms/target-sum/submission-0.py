class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}

        def dfs(i: int, total: int) -> int:
            # Base cases
            if i == len(nums):
                if total == target:
                    return 1
                return 0

            # Check cache
            if (i, total) in cache:
                return cache[(i, total)]

            # Define cache
            cache[(i, total)] = (
                dfs(i + 1, total + nums[i]) +
                dfs(i + 1, total - nums[i])
            )

            # Return cache
            return cache[(i, total)]

        return dfs(0, 0)

        # Time: O(m * n)
        # Space: O(m * n)
        