from collections import deque
from collections import defaultdict

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: 
            return 0

        # get the number of rows and cols for ease of use
        rows, cols = len(grid), len(grid[0])
        # What we also want to do is create a way to track all of the visited nodes
        # use a set to do so, simpler than a dictionary for our use case, since the existence of the "node" within the set provides that information 
        visited = set() 
        totalIslands = 0 

        def bfs(r,c):
            fifoQ = deque()
            visited.add((r,c))
            fifoQ.append((r,c))

            while fifoQ: 
                row, col = fifoQ.popleft()
                #check adjacent positions (there are 4 positions we can go) 
                directions = [[1,0], [0, 1], [-1, 0], [0, -1]] #down, right, up, left
                # loop through these directions (and check if they're valid or if they go out of bounds)
                for [addR, addC] in directions: 
                    newRow = row + addR
                    newCol = col + addC
                    if 0 <= newRow < rows and 0 <= newCol < cols and grid[newRow][newCol] == "1" and (newRow, newCol) not in visited: 
                        visited.add((newRow, newCol))
                        fifoQ.append((newRow, newCol))

        # need to iterate through the entirety of the 2d matrix
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited: 
                    # launch BFS 
                    bfs(r, c)
                    totalIslands += 1
        return totalIslands
# # FIFO Queue to implement BFS with 
# fifoQ = deque()
# # hash set to keep
# visited = defaultdict(int)

# # add the first node (coordinates)
# fifoQ.append((0,0))
# visited[(0,0)] = int(grid[0][0])

# while fifoQ: #while queue is not empty 
    
#     #pop the current node:
#     r, c = fifoQ.popleft()

#     #check value of node, and append it
#     totalIslands +=
