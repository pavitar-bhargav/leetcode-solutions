import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heaps = []
        for current in nums:
            heapq.heappush(heaps, current)
            if len(heaps) > k:
                heapq.heappop(heaps)
        return heaps[0]
        