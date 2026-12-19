class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = 0
        seen = defaultdict(int)
        seen[0] = 1
        result = 0

        for num in nums:
            prefix_sum += num
            target = prefix_sum - k
            if target in seen:
                result += seen[target]
            seen[prefix_sum] += 1
        
        return result