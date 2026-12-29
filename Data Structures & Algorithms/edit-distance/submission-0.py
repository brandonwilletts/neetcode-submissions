class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        cache = {}

        def dfs(i: int, j: int) -> int:
            # Base cases
            if j == n:
                return m - i
            
            if i == m:
                return n - j

            # Check cache
            if (i, j) in cache:
                return cache[(i, j)]

            # Build cache
            if word1[i] == word2[j]:
                cache[(i, j)] = dfs(i + 1, j + 1)
            else:
                cache[(i, j)] = 1 + min(
                    dfs(i, j + 1), # Insert
                    dfs(i + 1, j), # Delete
                    dfs(i + 1, j + 1) # Replace
                )
            
            # Return cache
            return cache[(i, j)]

        return dfs(0, 0)

        # Time: O(m * n)
        # Space: O(m * n)
