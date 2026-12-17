import numpy as np


def main():
  print("=== Task 1: NumPy Fundamentals ===\n")

  # 1. Creating 1D and 2D NumPy Arrays
  marks_1d = np.array([88, 74, 94, 35, 81, 96])
  scores_2d = np.array([
      [88, 92, 85],  # Student 1 (Math, Python, AI)
      [74, 78, 80],  # Student 2
      [94, 96, 95],  # Student 3
  ])

  print("1D Array (Student Marks):", marks_1d)
  print("2D Array (Subject Scores):\n", scores_2d)

  # 2. Array Shape and Dimensions
  print("\n--- Shape & Dimensions ---")
  print("1D Array Dimensions (ndim):", marks_1d.ndim)
  print("1D Array Shape:", marks_1d.shape)
  print("2D Array Dimensions (ndim):", scores_2d.ndim)
  print("2D Array Shape:", scores_2d.shape)

  # 3. Array Indexing and Slicing
  print("\n--- Indexing & Slicing ---")
  print("First element of 1D array:", marks_1d[0])
  print("Last element of 1D array:", marks_1d[-1])
  print("Slice [1:4] of 1D array:", marks_1d[1:4])
  print("2D Element at Row 2, Col 1:", scores_2d[2, 1])
  print("2D First two rows, first two columns:\n", scores_2d[:2, :2])

  # 4. Basic Mathematical Operations
  print("\n--- Mathematical Operations ---")
  print("Array + 5 (Grace Marks):", marks_1d + 5)
  print("Mean Marks:", round(np.mean(marks_1d), 2))
  print("Maximum Marks:", np.max(marks_1d))
  print("Minimum Marks:", np.min(marks_1d))
  print("Sum of Marks:", np.sum(marks_1d))


if __name__ == "__main__":
  main()