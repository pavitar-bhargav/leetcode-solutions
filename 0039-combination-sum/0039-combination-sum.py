class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res, path = [], []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                res.append(path.copy())
                return

            for i in range(start, len(candidates)):
                num = candidates[i]
                if num > remaining:
                    break  # sorted, so every later candidate is also too large

                path.append(num)
                backtrack(i, remaining - num)  # pass i (not i + 1) to allow reuse
                path.pop()

        backtrack(0, target)
        return res