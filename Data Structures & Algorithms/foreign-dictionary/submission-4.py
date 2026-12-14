class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Initialize adjacency list with every letter
        adj = {ch: set() for word in words for ch in word}

        # Build adjacency list
        for i in range(len(words) - 1):
            str1, str2 = words[i], words[i + 1]
            min_len = min(len(str1), len(str2))

            # Check if str2 is a prefix of str1
            if (
                len(str1) > len(str2) and 
                str1[:min_len] == str2[:min_len]
            ):
                return ""
            
            for j in range(min_len):
                if str1[j] != str2[j]:
                    adj[str1[j]].add(str2[j])
                    break
            
        # DFS Topological Sort (Post-Order + Recursion)
        output = []
        visiting, visited = set(), set()
        
        def dfs(ch: str):
            if ch in visiting:
                return False # Cyle

            if ch in visited:
                return True
            
            visiting.add(ch)

            for neighbor in adj[ch]:
                if not dfs(neighbor):
                    return False

            visiting.remove(ch)
            visited.add(ch)
            output.append(ch)

            return True

        for ch in adj:
            if not dfs(ch):
                return ""
        
        return "".join(output[::-1])

        # Time: O(N + V + E)
        # Space: O(V + E)
