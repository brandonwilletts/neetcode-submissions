class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        cache = {}

        def dfs(i, j):
            # Base case
            if j == n:
                return i == m

            # Check cache
            if (i, j) in cache:
                return cache[(i, j)]

            # Build cache
            match = (
                i < m and
                (s[i] == p[j] or p[j] == ".")
            )

            if (j + 1) < n and p[j + 1] == "*":
                cache[(i, j)] = (
                    dfs(i, j + 2) or # Don't include *
                    match and dfs(i + 1, j) # Include *
                )
                return cache[(i, j)]
            
            if match:
                cache[(i, j)] = dfs(i + 1, j + 1)
                return cache[(i, j)]
            
            cache[(i, j)] = False
            return cache[(i, j)]

        return dfs(0, 0)

        # Time: O(m * n)
        # Space: O(m * n)
            