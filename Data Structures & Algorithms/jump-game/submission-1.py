class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Memoization
        n = len(nums)
        cache = {}

        def dfs(i: int) -> bool:
            # Base cases
            if i == (n - 1):
                return True

            if i > (n - 1) or nums[i] == 0:
                return False

            # Check cache
            if i in cache:
                return cache[i]

            # Build cache
            cache[i] = False

            for j in range(i + 1, i + nums[i] + 1):
                if dfs(j):
                    cache[i] = True
                    break

            # Return cache
            return cache[i]

        return dfs(0)

        # Time: O(n^2)
        # Space: O(n)
