class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        total_rows = len(grid)
        total_cols = len(grid[0])
        max_area = 0

        def IslandArea(row, col):
            if row < 0 or row >= total_rows or col < 0 or col >= total_cols:
                return 0
            if grid[row][col] == 0:
                return 0
            
            grid[row][col] = 0

            down = IslandArea(row+1, col)
            up = IslandArea(row-1, col)
            left = IslandArea(row, col-1)
            right = IslandArea(row, col+1)

            return 1 + up + down + left + right

        for row in range(total_rows):
            for col in range(total_cols):
                if grid[row][col] == 1:
                    current_area = IslandArea(row, col)
                    max_area = max(max_area, current_area)
        return max_area
