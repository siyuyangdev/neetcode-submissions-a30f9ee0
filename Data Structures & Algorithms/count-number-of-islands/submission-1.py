class Solution:
    # Time and Space complexity are both O(mn)
    # This solution uses 2 arrays to store origianl array and visited array, 
    # the optimal solution uses "in-place modification" to mark visited cell on original array.
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        # Initialize visited array
        visited = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(False)
            visited.append(row)


        def dfs(i, j):
            # Base Case 1: outside of grid
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return

            # Base Case 2: cell is water (0)
            if grid[i][j] == '0':
                return

            # Base Case 3: stop explore the cell if cell is already benn visited
            if visited[i][j]:
                return

            # DFS must mark current cell as visited before recursively explore its neighbors.
            visited[i][j] = True

            # explore four neighbors
            dfs(i - 1, j)
            dfs(i + 1, j)
            dfs(i, j - 1)
            dfs(i, j + 1)

        # Search the entire graph    
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1' and not visited[i][j]:
                    dfs(i, j)
                    count += 1
        return count


 

          


            

        