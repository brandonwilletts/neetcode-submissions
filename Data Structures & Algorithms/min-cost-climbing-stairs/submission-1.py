class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Tabulation + OS
        prev2, prev1 = 0, cost[-1]

        for i in range(len(cost) - 2, -1, -1):
            tmp = prev1
            prev1 = cost[i] + min(prev1, prev2)
            prev2 = tmp

        return min(prev1, prev2)

        # Time: O(n)
        # Space: O(1)
