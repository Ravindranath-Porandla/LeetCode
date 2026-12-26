class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        unq_bulbs = [bulb for bulb, freq in freq.items() if freq&1]
        unq_bulbs.sort()
        return unq_bulbs