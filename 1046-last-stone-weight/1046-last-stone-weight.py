class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            h1 = stones.pop()
            h2 = stones.pop()

            if h1 != h2:
                left = h1 - h2
                stones.append(left)

        if len(stones) == 1:
            return stones[0]
        else:
            return 0

            