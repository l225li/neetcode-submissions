class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        used = [False] * len(nums)

        def backtrack(startIndex, path):
            res.append(path.copy())

            for i in range(startIndex, len(nums)):
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
                used[i] = False
        
        backtrack(0, [])
        return res