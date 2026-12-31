class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []

        def backtrack(start: int) -> None:
            if start == len(nums):
                res.append(nums.copy())
                return

            for i in range(start, len(nums)):
                nums[start], nums[i] = nums[i], nums[start]  
                backtrack(start + 1)
                nums[start], nums[i] = nums[i], nums[start]  
        backtrack(0)
        return res