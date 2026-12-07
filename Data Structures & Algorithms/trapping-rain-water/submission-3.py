class Solution:
    def trap(self, height: List[int]) -> int:
        stack = []
        res = 0

        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                mid_height = height[stack.pop()]
                if stack:
                    right_height = height[i]
                    left_height = height[stack[-1]]
                    h = min(right_height, left_height) - mid_height
                    w = i - stack[-1] - 1
                    res += h * w
            stack.append(i)
        
        return res