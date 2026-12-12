class Solution:
    def jump(self, nums: List[int]) -> int:
        cur_distance = 0
        res = 0 
        next_distance = 0

        for i in range(len(nums) - 1):
            next_distance = max(next_distance, i + nums[i])
            if i == cur_distance:
                cur_distance = next_distance
                res += 1
        
        return res