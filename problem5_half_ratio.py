# problem5_half_ratio.py

import os
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Setup and function
# -------------------------------

# Function to generate wheat chessboard (from Problem 2)
def wheat_board(n, m):
    board = []
    count = 1  # starting grain
    for i in range(n):
        row = []
        for j in range(m):
            row.append(count)
            count *= 2   # double for next square
        board.append(row)
    return np.array(board, dtype=np.uint64)  # return as ndarray for calculations

# Create 8x8 board
board = wheat_board(8, 8)
print("8x8 Wheat Board created.")

# -------------------------------
# Compute sums of halves
# -------------------------------

# First half: rows 0 to 3
first_half = board[:4, :]
sum_first_half = first_half.sum()
print("Sum of first half (rows 0-3):", sum_first_half)

# Second half: rows 4 to 7
second_half = board[4:, :]
sum_second_half = second_half.sum()
print("Sum of second half (rows 4-7):", sum_second_half)

# -------------------------------
# Compute ratio
# -------------------------------

ratio = sum_second_half / sum_first_half
print("The second half is", ratio, "times the first half.")

# -------------------------------
# Plot the comparison
# -------------------------------

# Ensure plots folder exists
os.makedirs("plots", exist_ok=True)

# Data: sums from above
sums = [sum_first_half, sum_second_half]

# Labels
labels = ["First Half (rows 0-3)", "Second Half (rows 4-7)"]

# Plot
plt.figure(figsize=(6,4))
plt.bar(labels, sums, color=["skyblue", "salmon"])
plt.ylabel("Number of wheat grains")
plt.title("Wheat Grains: First Half vs Second Half")
plt.tight_layout()

# Save figure
plt.savefig("plots/half_ratio.png")
print("Bar chart saved to plots/half_ratio.png")

# Optionally open the image using default viewer (Windows / macOS / Linux)
import sys
file_path = os.path.abspath("plots/half_ratio.png")

if sys.platform.startswith('win'):
    os.startfile(file_path)  # Windows
elif sys.platform.startswith('darwin'):
    import subprocess
    subprocess.run(["open", file_path])  # macOS
else:
    import subprocess
    subprocess.run(["xdg-open", file_path])  # Linux
