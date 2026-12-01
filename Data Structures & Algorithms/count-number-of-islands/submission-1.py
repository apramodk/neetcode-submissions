class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        lr, lc = len(grid), len(grid[0])

        def dfs(row, col):
            nonlocal grid
            if grid[row][col] == "0":
                return

            grid[row][col] = "0"
            direct = [[0,1], [0,-1], [1,0], [-1,0]]   

            for ir, ic in direct:
                r = row + ir
                c = col + ic
                if r >= 0 and r < lr and c >= 0 and c < lc:
                    dfs(r,c)

    
        for r in range(len(grid)):
            for c, val in enumerate(grid[r]):
                if val == "1":
                    dfs(r,c)
                    count += 1

        return count
