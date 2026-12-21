class Solution:
    def numDecodings(self, s: str) -> int:
        # Dynamic Programming (Bottom-Up)

        # Initialize end of string
        dp = {len(s) : 1}

        # Traverse in reverse
        for i in range(len(s) - 1, -1, -1):
            # Base Case 1: A decoding cannot start with 0, so this path is invalid.
            if s[i] == '0':
                dp[i] = 0

            # Base Case 2: Decoding is valid, pass along running count from (i + 1)
            else:
                dp[i] = dp[i + 1]

            # There are two valid paths (singles and double) from for digits i | i + 1
            # Add 1 to (i + 2) count
            if i < (len(s) - 1) and (10 <= int(s[i] + s[i + 1]) <= 26):
                dp[i] += dp[i + 2]

        return dp[0]

        # Time: O(n)
        # Space: O(n)
