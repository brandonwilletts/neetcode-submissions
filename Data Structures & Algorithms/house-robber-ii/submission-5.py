class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        def helper(start, end) -> int:
            rob1, rob2 = 0, 0

            for i in range(start, end + 1):
                curr = max(rob1 + nums[i], rob2)
                rob1 = rob2
                rob2 = curr

            return rob2

        return max(helper(0, n - 2), helper(1, n - 1))

        # Time: O(n)
        # Space: O(1)