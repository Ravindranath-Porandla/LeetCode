class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n - 1
        mx_water = float('-inf')

        while left < right:
            mx_water = max(mx_water, abs(left - right) * min(height[left], height[right]))

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return mx_water
