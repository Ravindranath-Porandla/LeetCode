class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        avg_max = float('-inf')
        total = 0
        n = len(nums)

        for i in range(k):
            total += nums[i]
        
        if n <= 1 or n == k:
            return total / k
        

        left = 0
        right = k

        # avg_max = total

        while right < n:
            avg_max = max(avg_max, total)
            total -= nums[left]
            total += nums[right]
            left += 1
            right += 1
            avg_max = max(avg_max, total)
                
        return avg_max / k