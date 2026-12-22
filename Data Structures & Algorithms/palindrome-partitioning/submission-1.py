class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def backtrack(startIndex, path):
            if startIndex == len(s):
                res.append(path.copy())
                return
            
            for i in range(startIndex, len(s)):
                if self.isPali(startIndex, i, s):
                    path.append(s[startIndex:i + 1])
                    backtrack(i + 1, path)
                    path.pop()
        
        backtrack(0, [])
        return res
    
    def isPali(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True