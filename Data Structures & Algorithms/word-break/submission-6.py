class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # DP
        n = len(s)
        dp = [False] * n

        # Base Case
        dp.append(True)

        for i in range(n - 1, -1, -1):
            for word in wordDict:
                if (
                    i + len(word) <= n and
                    s[i:i + len(word)] == word
                ):
                    dp[i] = dp[i + len(word)]
                
                if dp[i]:
                    break

        return dp[0]

        # Time: O(n^2 * m)
        # Space: O(n)
        