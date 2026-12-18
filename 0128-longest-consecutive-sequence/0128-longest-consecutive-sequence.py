class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        result = 0

        for num in seen:
            if (num - 1) not in seen:
                cnt = 1
                while (num + cnt) in seen:
                    cnt += 1
                result = max(cnt, result)
        
        return result
