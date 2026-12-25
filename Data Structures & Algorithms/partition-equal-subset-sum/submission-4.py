class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Memoization
        total = sum(nums)

        if total % 2 != 0:
            return False

        cache = {}

        def dfs(i: int, subset1: int) -> bool:
            subset2 = total - subset1

            # Base cases                
            if subset1 == subset2:
                return True

            if subset1 > subset2 or i >= len(nums):
                return False

            # Check if already solved
            if (i, subset1) in cache:
                return cache[(i, subset1)]

            # Solve and store result
            cache[(i, subset1)] = (
                dfs(i + 1, subset1) or
                dfs(i + 1, subset1 + nums[i])
            )
            
            return cache[(i, subset1)]

        return dfs(0, 0)

        # Time: O(n^2)
        # Space: O(n^2)
        