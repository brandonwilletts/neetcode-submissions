class Solution:
    def longestPalindrome(self, s: str) -> str:
        output = [0,0]
        output_len = 1

        for i in range(len(s)):
            l, r = i, i

            # Expand across duplicates
            while (r + 1) < len(s) and s[r + 1] == s[l]:
                r += 1
        
            # Expand across valid palindrome
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > output_len:
                    output = [l, r]
                    output_len = r - l + 1
                l -= 1
                r += 1

        return s[output[0]:output[1] + 1]

        # Time: O(n^2)
        # Space: O(n)
