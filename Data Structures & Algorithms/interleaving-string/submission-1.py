class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # Memoization
        if len(s3) != len(s1) + len(s2):
            return False
            
        cache = {}

        def dfs(i: int, j: int) -> bool:
            # Base case
            if i == len(s1) and j == len(s2):
                return True

            # Check cache
            if (i, j) in cache:
                return cache[(i, j)]

            # Build cache
            if (
                i < len(s1) and
                s1[i] == s3[i + j] and
                dfs(i + 1, j)
            ):
                return True

            if (
                j < len(s2) and
                s2[j] == s3[i + j] and
                dfs(i, j + 1)
            ):
                return True

            cache[(i, j)] = False

            # Return cache
            return False

        return dfs(0, 0)

        # Time: O(m * n)
        # Space: O(m * n) - call stack
