class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        def rob1(start_idx, end_idx) -> int:
            curr = max(nums[start_idx], nums[start_idx + 1])
            prev = nums[start_idx]

            for i in range(start_idx + 2, end_idx + 1):
                tmp = curr
                curr = max(nums[i] + prev, curr)
                prev = tmp

            return curr

        return max(rob1(0, n - 2), rob1(1, n - 1))

        # Time: O(n)
        # Space: O(1)