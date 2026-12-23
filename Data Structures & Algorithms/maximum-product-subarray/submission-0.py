class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = curr_min = nums[0]
        output = curr_max

        for i in range(1, len(nums)):
            num = nums[i]

            # If negative, swap min and max
            if num < 0:
                curr_max, curr_min = curr_min, curr_max

            curr_max = max(num, curr_max * num)
            output = max(output, curr_max)

            curr_min = min(num, curr_min * num)

        return output

        # Time: O(n)
        # Space: O(1)
            