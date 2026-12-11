class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.scores = nums

    def add(self, val: int) -> int:
        self.scores.append(val)
        self.scores.sort(reverse = True)
        return self.scores[self.k - 1]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)