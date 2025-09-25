#!/usr/bin/env python3
"""
problem2_wheat.py
Create an n x m wheat board (doubling each square), print 8x8 example and the total.
"""
import numpy as np

def wheat_board(n, m):
    """Return an n x m ndarray where squares double left-to-right, top-to-bottom."""
    total = n * m
    indices = np.arange(total, dtype=np.uint64)   # 0 .. total-1 (uint64 to avoid overflow)
    vals = 2 ** indices                            # 2^0, 2^1, ...
    return vals.reshape((n, m))

def main():
    # Example: create and show 8x8 board and its total
    board = wheat_board(8, 8)
    print("8x8 wheat board (first and last row shown):")
    print(board[0])          # first row
    print(board[-1])         # last row
    total = board.sum()
    print("\nTotal grains on 8x8 board: {}".format(total))

if __name__ == "__main__":
    main()
