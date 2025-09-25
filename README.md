# Wheat and Chess Problem

---

### **Purpose**
- Practice with NumPy (numerical Python library).
- Learn how to visualize data with graphs.

---

### **Problem Description**
- On a chessboard, grains of wheat double on each square:  
  1 on the first, 2 on the second, 4 on the third, and so on.  
- Question: How many grains are there on an 8×8 chessboard in total?

---

## Assignments

### **[Problem 1] Number of wheat on a 2 x 2 square chess board**
**Output:**
```
2x2 Chess Board with Wheat Grains:
[[1 2]
 [4 8]]
```

---

### **[Problem 2] Expansion to n × m mass**
**Output:**
```
8x8 wheat board (first and last row shown):
[1 2 4 8 16 32 64 128]
[72057594037927936 144115188075855872 288230376151711744 576460752303423488 1152921504606846976 2305843009213693952 4611686018427387904 9223372036854775808]

Total grains on 8x8 board: 18446744073709551615
```

---

### **[Problem 3] Total Grains and Column Averages**
**Column averages (first few values shown):**
```
[1 2 4 8 16 32 64 128 ...]
```
**Bar chart:**  
![Column Averages](plots/column_avg.png)

---

### **[Problem 4] Heatmap of the number of wheat**
**Heatmap:**  
![Heatmap](plots/heatmap_wheat.png)

---

### **[Problem 5] First Half vs. Second Half**
**Output:**
```
Sum of first half (rows 0-3): 65535
Sum of second half (rows 4-7): 4294967295
The second half is 65536 times the first half.
```
**Comparison chart:**  
![First vs Second Half](plots/half_ratio.png)

---

### **[Problem 6] Alternative Calculation Methods**
**Output:**
```
8x8 Wheat Board (np.append) created:
[[1 2 4 8 16 32 64 128]
 [256 512 1024 2048 4096 8192 16384 32768]
 ...
 [72057594037927936 144115188075855872 ... 9223372036854775808]]

Cumulative sum (append method): 18446744073709551615
Cumulative sum (broadcast method): 18446744073709551615
```

---

### **[Problem 7] Compare Performance**
**Execution times (measured with `%%timeit` in Jupyter):**
```
Method 1 (loops): 12.4 μs ± 520 ns per loop
Method 2 (append): 12.9 μs ± 1.08 μs per loop
Method 3 (broadcast): 9.03 μs ± 327 ns per loop
```

**Optional table format (for cleaner GitHub rendering):**

| Method       | Time (mean ± std)          |
|-------------|---------------------------|
| Loops        | 12.4 μs ± 520 ns         |
| Append       | 12.9 μs ± 1.08 μs        |
| Broadcast    | 9.03 μs ± 327 ns         |

---

### **Tools Used**
- Python  
- NumPy  
- Matplotlib (for visualization)

---

## Author
**Assignment:** Wheat and Chess Problem  
**Name:** Victor Karisa  
**Date:** 20/09/2025