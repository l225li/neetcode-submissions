class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letterMap = [
            "",     # 0
            "",     # 1
            "abc",  # 2
            "def",  # 3
            "ghi",  # 4
            "jkl",  # 5
            "mno",  # 6
            "pqrs", # 7
            "tuv",  # 8
            "wxyz"  # 9
        ]

        if not digits:
            return []
        
        res = []

        def backtrack(startIndex, path):
            if startIndex == len(digits):
                res.append("".join(path))
                return
            
            for c in letterMap[int(digits[startIndex])]:
                path.append(c)
                backtrack(startIndex + 1, path)
                path.pop()
        backtrack(0, [])
        return res
