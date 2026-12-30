class Solution:
    def rob(self, nums: List[int]) -> int:
        # Tabulation + SO
        n = len(nums)

        if n == 1:
            return nums[0]
        
        if n == 2:
            return max(nums[0], nums[1])

        def rob1(l: int, r: int) -> int:
            prev2, prev1 = 0, nums[r]

            for i in range(r - 1, l - 1, -1):
                tmp = prev1
                prev1 = max(prev1, nums[i] + prev2)
                prev2 = tmp

            return prev1

        return max(
            rob1(0, n - 2), 
            rob1(1, n - 1)
        )

        # Time: O(n)
        # Space: O(1)
        