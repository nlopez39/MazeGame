import random
from collections import deque


# my first python program
# make a 5 X 5 2D matrix
rows, cols = 5, 5
matrix = [[0 for _ in range(rows)] for _ in range(cols)]


# function to randomize the start and end positions in the matrix
def randomize_start_end():
    global start_row, start_col, end_row, end_col, start, end
    start_row = random.randint(0, rows - 1)
    start_col = random.randint(0, cols - 1)

    end_row = random.randint(0, rows - 1)
    end_col = random.randint(0, cols - 1)

    start = (start_row, start_col)
    end = (end_row, end_col)


randomize_start_end()
while start == end:
    randomize_start_end()


matrix[start[0]][start[1]] = "S"
matrix[end[0]][end[1]] = "E"


# randomly place walls in the matrix, avoiding the start and end positions
for row_index in range(rows):
    for col_index in range(cols):
        if random.random() < 0.25:
            if (
                matrix[row_index][col_index] == "S"
                or matrix[row_index][col_index] == "E"
            ):
                continue
            matrix[row_index][col_index] = "#"


def bfs(matrix, start, end):
    rows = len(matrix)
    cols = len(matrix[0])

    distance = {}
    distance[start] = 0  # set the distance of the start node to 0

    # print the path
    path = []

    parent = {}
    parent[start] = None  # set the parent of the start node to None

    queue = deque()
    queue.append(start)
    visited = set()
    visited.add(start)

    # set up the directions we can move in the matrix
    rowdirections = [-1, 1, 0, 0]  # up, down, left, right
    coldirections = [0, 0, -1, 1]

    while queue:
        current = queue.popleft()

        if current == end:
            break  # path found, reconstruct the path

        # take current and calculate the next positions we can move to
        for i in range(4):
            newrow = current[0] + rowdirections[i]
            newcol = current[1] + coldirections[i]

            # check if the new position is within the bounds of the matrix
            if newrow < 0 or newrow >= rows or newcol < 0 or newcol >= cols:
                continue
            # check if the new position is a wall or has already been visited
            if matrix[newrow][newcol] == "#" or (newrow, newcol) in visited:
                continue
            # if the new position is valid, add it to the queue and mark it as visited
            # the pareent of the new position is the current position
            visited.add((newrow, newcol))
            distance[(newrow, newcol)] = distance[current] + 1
            parent[(newrow, newcol)] = current
            queue.append((newrow, newcol))

    # reconstruct the path
    if end not in parent:
        return False  # return False if no path is found

    # reconstruct the path from end to start using the parent dictionary
    current = end
    while current is not None:
        # append current before updating it to the parent of current
        path.append(current)
        current = parent[current]
    # reverse the path to get it from start to end
    path.reverse()
    return path  # return the path if found


path2 = bfs(matrix, start, end)

# print out the path in the matrix, mark the path with a * and print the matrix
if path2:
    for position in path2:
        if position != start and position != end:  # don't override start and end
            matrix[position[0]][position[1]] = "*"
    print("\nShortest Path found:")
    for row in matrix:
        print(" ".join(str(cell) for cell in row))
else:
    print("No path found.")
