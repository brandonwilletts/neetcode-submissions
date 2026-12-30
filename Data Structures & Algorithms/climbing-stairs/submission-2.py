class Solution:
    def climbStairs(self, n: int) -> int:
        # Tabulation + SO 
        prev2, prev1 = 0, 1

        for i in range(1, n + 1):
            tmp = prev1
            prev1 += prev2
            prev2 = tmp

        return prev1

        # Time: O(n)
        # Space: O(1)
