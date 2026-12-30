class Solution:
    def rob(self, nums: List[int]) -> int:
        # Memoization
        if len(nums) == 1:
            return nums[0]
            
        cache = {}

        def dfs(l: int, r: int) -> int:
            if l > r:
                return 0

            if (l, r) in cache:
                return cache[(l, r)]

            cache[(l, r)] = max(
                dfs(l + 1, r),
                nums[l] + dfs(l + 2, r)
            )

            return cache[(l, r)]
        
        return max(
            dfs(0, len(nums) - 2), 
            dfs(1, len(nums) - 1)
        )

        # Time: O(n)
        # Space; O(n)
