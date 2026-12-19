class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n < 2:
            return nums[0]

        nums.append(0)
        
        for i in range(n - 3, -1, -1):
            nums[i] += max(nums[i + 2], nums[i + 3])

        return max(nums[0], nums[1])

        # Time: O(n)
        # Space: O(1)
        