class Solution:
    def longestPalindrome(self, s: str) -> str:
        output = s[0]

        for i in range(len(s)):
            l, r = i, i

            # Expand across duplicates
            while (r + 1) < len(s) and s[r + 1] == s[l]:
                r += 1
        
            # Expand across valid palindrome
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if len(s[l:r + 1]) > len(output):
                    output = s[l:r + 1]
                l -= 1
                r += 1

        return output

        # Time: 
        # Space: 
