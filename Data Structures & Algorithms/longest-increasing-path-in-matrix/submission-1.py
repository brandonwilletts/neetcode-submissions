class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # Memoization
        ROWS, COLS = len(matrix), len(matrix[0])
        DIRECTIONS = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        max_path = 0
        cache = {}

        def dfs(r: int, c: int, prev: int) -> int:
            # Base cases
            if not(0 <= r < ROWS and 0 <= c < COLS):
                return 0

            if matrix[r][c] <= prev:
                return 0

            # Check cache
            if (r, c) in cache:
                return cache[(r, c)]

            # Build cache
            cache[(r, c)] = 1

            for r_add, c_add in DIRECTIONS:
                cache[(r, c)] = max(
                    cache[(r, c)], 
                    1 + dfs(r + r_add, c + c_add, matrix[r][c])
                )

            # Return cache
            return cache[(r, c)]

        for r in range(ROWS):
            for c in range(COLS):
                max_path = max(max_path, dfs(r, c, -1))

        return max_path

        # Time: O(m * n)
        # Space: O(m * n)
        