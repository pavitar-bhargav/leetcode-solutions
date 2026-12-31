class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = nums[0]
        curr = 0

        for num in nums:
            curr = max(num, curr + num)
            best = max(best, curr)

        return best