import numpy as np
import pandas as pd


def main():
  # 1. Variables, Data Types & User Input (AI Pass/Fail Predictor)
  print("=== Part 1: AI Student Pass/Fail & Eligibility Predictor ===")
  student_name = input("Enter student name: ")
  marks = float(input("Enter exam marks (out of 100): "))
  attendance = int(input("Enter attendance percentage: "))

  # 2. Operators (Arithmetic, Comparison, Logical)
  grace_marks = 2.5
  final_score = marks + grace_marks
  is_passed = (final_score >= 40) and (attendance >= 75)

  print("\n--- Variable Data Types & Prediction ---")
  print("Student Name:", student_name, "| Type:", type(student_name).__name__)
  print("Final Score:", final_score, "| Type:", type(final_score).__name__)
  print("Attendance:", attendance, "| Type:", type(attendance).__name__)
  print("Pass Eligibility:", is_passed, "| Type:", type(is_passed).__name__)
  print("AI Prediction Result:", "PASS" if is_passed else "FAIL")

  # 3. Lists, Dictionaries, Loops, NumPy & Pandas (Dataset Processing)
  print("\n=== Part 2: Batch Student Dataset Analysis ===")
  dataset = [
      {"student": "Siddhi", "hours_studied": 5, "score": 88},
      {"student": "Charu", "hours_studied": 3, "score": 72},
      {"student": "Ruchi", "hours_studied": 7, "score": 95},
  ]

  for record in dataset:
    status = "Pass (High)" if record["score"] >= 80 else "Pass (Average)"
    print(
        f"{record['student']}: Hours={record['hours_studied']}, "
        f"Score={record['score']} -> {status}"
    )

  scores = np.array([88, 72, 95])
  print("\nNumPy Scores Array:", scores)
  print("Mean Score:", np.mean(scores))
  print("Max Score:", np.max(scores))

  df = pd.DataFrame(dataset)
  print("\nPandas DataFrame:")
  print(df)


if __name__ == "__main__":
  main()