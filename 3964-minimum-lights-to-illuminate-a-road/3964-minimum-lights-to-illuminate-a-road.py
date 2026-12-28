class Solution:
    def minLights(self, lights: list[int]) -> int:
        lit = set()
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n, i + lights[i] + 1)

                diff[left] += 1
                diff[right] -= 1
        
        ans = 0
        cnt = 0
        active = 0
        
        for i in range(n):
            active += diff[i]
            if active == 0:
                cnt += 1
            else:
                ans += math.ceil(cnt / 3)
                cnt = 0

        ans += math.ceil(cnt / 3)
        return ans