class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Recursion + Caching
        
        cache = {}
        n = len(s)
        
        def dfs(start: int) -> bool:
            if start == n:
                return True

            for i in range(n - start):
                end = start + i
                if s[start:end + 1] in wordDict:
                    remaining = end + 1
                    
                    if remaining in cache:
                        if cache[remaining]:
                            return True
                        else:
                            continue

                    cache[remaining] = dfs(remaining)

                    if cache[remaining]:
                        return True
            
            return False

        return dfs(0)

        # Time: O(n^3 + n^2 * m)
        # Space: O(n)