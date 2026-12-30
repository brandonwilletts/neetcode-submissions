class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Tabulation
        dp = [False] * len(nums)
        dp[-1] = True

        for i in range(len(nums) - 2, -1, -1):
            for j in range(i + 1, i + nums[i] + 1):
                if dp[j] == True:
                    dp[i] = True
                    break
        
        return dp[0]

        # Time: O(n^2)
        # Space: O(n)