class Solution:
    def countSubstrings(self, s: str) -> int:
        output = 0

        for i in range(len(s)):
            l, r = i, i

            # Expand across duplicate letters
            while (r + 1) < len(s) and s[r + 1] == s[l]:
                output += 1
                r += 1

            # Expand across valid palindromes
            while l >= 0 and r < len(s) and s[l] == s[r]:
                output += 1
                l -= 1
                r += 1

        return output

        # Time: O(n^2)
        # Space: O(1)
