# problem3_wheat.py
import os
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import sys

# Ensure plots folder exists
os.makedirs("plots", exist_ok=True)

# Wheat board (8x8 chessboard)
board = np.array([
    [1, 2, 4, 8, 16, 32, 64, 128],
    [256, 512, 1024, 2048, 4096, 8192, 16384, 32768],
    [65536, 131072, 262144, 524288, 1048576, 2097152, 4194304, 8388608],
    [16777216, 33554432, 67108864, 134217728, 268435456, 536870912, 1073741824, 2147483648],
    [4294967296, 8589934592, 17179869184, 34359738368, 68719476736, 137438953472, 274877906944, 549755813888],
    [1099511627776, 2199023255552, 4398046511104, 8796093022208, 17592186044416, 35184372088832, 70368744177664, 140737488355328],
    [281474976710656, 562949953421312, 1125899906842624, 2251799813685248, 4503599627370496, 9007199254740992, 18014398509481984, 36028797018963968],
    [72057594037927936, 144115188075855872, 288230376151711744, 576460752303423488, 1152921504606846976, 2305843009213693952, 4611686018427387904, 9223372036854775808]
], dtype=object)  # Use object dtype to avoid overflow

# Compute column averages safely
col_means = board.mean(axis=0)
print("Column averages:", col_means)

# Scale for plotting (x10^15 grains)
scaled_col_means = np.array([x / 1e15 for x in col_means])

# Plot
plt.figure(figsize=(8,5))
plt.bar(np.arange(1, 9), scaled_col_means)
plt.xlabel("Column")
plt.ylabel("Average wheat (x10^15 grains)")
plt.title("Average Wheat per Column")
plt.tight_layout()

# Save figure
plt.savefig("plots/column_avg.png")
print("Bar chart saved to plots/column_avg.png")

# Open the saved image using the default image viewer
file_path = os.path.abspath("plots/column_avg.png")
if sys.platform.startswith('win'):
    os.startfile(file_path)  # Windows
elif sys.platform.startswith('darwin'):
    subprocess.run(["open", file_path])  # macOS
else:
    subprocess.run(["xdg-open", file_path])  # Linux
