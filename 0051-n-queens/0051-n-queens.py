class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        cols, pos_diag, neg_diag = set(), set(), set()
        queens = [] 
        def backtrack(r: int) -> None:
            if r == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return

            for c in range(n):
                if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                    continue

                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                queens.append(c)

                backtrack(r + 1)

                queens.pop()
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)

        backtrack(0)
        return res