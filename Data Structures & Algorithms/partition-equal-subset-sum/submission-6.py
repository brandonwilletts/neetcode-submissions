class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Tabulation
        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2
        sums = set([0])

        for num in nums:
            temp = set()
            for summ in sums:
                if summ + num == target:
                    return True
                temp.add(summ)
                temp.add(summ + num)
            sums = temp

        return False

        # Time: O(n^2)
        # Space: O(n)
        