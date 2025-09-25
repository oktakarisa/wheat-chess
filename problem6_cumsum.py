# problem6_cumsum.py
import numpy as np

# --- Method 1: iterative append ---
def wheat_board_append(n, m):
    board = []
    count = 1
    for i in range(n):
        row = []
        for j in range(m):
            row.append(count)
            count *= 2
        board.append(row)
    return np.array(board, dtype=np.uint64)

# --- Method 2: broadcasting ---
def wheat_board_broadcast(n, m):
    row_indices = np.arange(n, dtype=np.uint64).reshape(-1, 1)
    col_indices = np.arange(m, dtype=np.uint64)
    board = 2 ** (row_indices * m + col_indices)
    return board

# Create 8x8 boards
board_append = wheat_board_append(8, 8)
board_broadcast = wheat_board_broadcast(8, 8)

# Print boards
print("8x8 Wheat Board (np.append) created:\n", board_append)
print("\n8x8 Wheat Board (broadcast) created:\n", board_broadcast)

# Cumulative sums
cumsum_append = board_append.cumsum()
cumsum_broadcast = board_broadcast.cumsum()

print("\nCumulative sum (append method):", cumsum_append[-1])
print("Cumulative sum (broadcast method):", cumsum_broadcast[-1])