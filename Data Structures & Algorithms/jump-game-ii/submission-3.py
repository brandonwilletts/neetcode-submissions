class Solution:
    def jump(self, nums: List[int]) -> int:
        # Tabulation
        dp = [math.inf] * len(nums)
        dp[-1] = 0

        for i in range(len(nums) - 2, -1, -1):
            for j in range(i + 1, i + nums[i] + 1):
                if j < len(nums):
                    dp[i] = min(dp[i], 1 + dp[j])

        return dp[0]

        # Time: O(n^2)
        # Space: O(n)
