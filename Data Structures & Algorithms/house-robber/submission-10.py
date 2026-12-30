class Solution:
    def rob(self, nums: List[int]) -> int:
        # Tabulation + SO
        prev2, prev1 = 0, nums[-1]

        for i in range(len(nums) - 2, -1, -1):
            tmp = prev1
            prev1 = max(nums[i] + prev2, prev1)
            prev2 = tmp

        return prev1

        # Time: O(n)
        # Space: O(1)
        