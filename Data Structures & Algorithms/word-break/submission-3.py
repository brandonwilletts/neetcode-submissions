class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        
        def dfs(word: str) -> bool:
            if not word:
                return True

            for i in range(len(word)):
                if word[:i + 1] in wordDict:
                    remaining = word[i + 1:]
                    
                    if remaining in cache:
                        if cache[remaining]:
                            return True
                        else:
                            continue
                            
                    cache[remaining] = dfs(remaining)

                    if cache[remaining]:
                        return True
            
            return False

        return dfs(s)

        # Time: 
        # Space: 