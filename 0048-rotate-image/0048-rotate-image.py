class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        matrix.reverse()  

        n = len(matrix)
        for r in range(n):
            for c in range(r + 1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c] 