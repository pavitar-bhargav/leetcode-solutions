class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = 0

        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                else:
                    left = -1
                count = (mid - left) * (right - mid)
                total_sum += nums[mid] * count
            stack.append(right)

        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                if stack:
                    left = stack[-1]
                else:
                    left = -1
                count = (mid - left) * (right - mid)
                total_sum -= nums[mid] * count
            stack.append(right)

        return total_sum