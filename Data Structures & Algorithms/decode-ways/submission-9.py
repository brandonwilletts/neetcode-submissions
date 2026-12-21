class Solution:
    def numDecodings(self, s: str) -> int:
        # Dynamic Programming (Bottom-Up) - Space Optimized

        # Initialize end of string (dp1: i + 1, dp2: i + 2)
        dp1, dp2 = 1, 0
        curr = dp2

        # Traverse in reverse
        for i in range(len(s) - 1, -1, -1):
            # Base Case 1: A decoding cannot start with 0, so this path is invalid.
            if s[i] == '0':
                curr = 0

            # Base Case 2: Decoding is valid, pass along running count from (i + 1)
            else:
                curr = dp1

            # There are two valid paths (singles and double) from for digits i | i + 1
            # Add 1 to (i + 2) count
            if i < (len(s) - 1) and (10 <= int(s[i] + s[i + 1]) <= 26):
                curr += dp2
            
            # Shift values
            dp2 = dp1
            dp1 = curr
            curr = 0

        return dp1

        # Time: O(n)
        # Space: O(1)
