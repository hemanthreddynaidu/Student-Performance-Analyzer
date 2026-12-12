import pandas as pd

# Load student dataset
DATA_PATH = "dataset/college_student_management_data.csv"

df = pd.read_csv(DATA_PATH)


def display_dataset_info():

    print("\n========== STUDENT PERFORMANCE ANALYZER ==========")

    print("\n1. DATASET OVERVIEW")
    print("--------------------------------")
    print("Total Students:", len(df))
    print("Total Features:", len(df.columns))

    print("\n2. ACADEMIC STATISTICS")
    print("--------------------------------")
    print("Average GPA:", round(df["GPA"].mean(), 2))
    print("Average Course Grade:", round(df["avg_course_grade"].mean(), 2))
    print("Average Attendance:", round(df["attendance_rate"].mean() * 100, 2), "%")

    print("\n3. ACADEMIC RISK DISTRIBUTION")
    print("--------------------------------")
    print(df["risk_level"].value_counts())

    print("\n4. STUDENT ENROLLMENT STATUS")
    print("--------------------------------")
    print(df["enrollment_status"].value_counts())

    print("\n5. STUDENTS BY MAJOR")
    print("--------------------------------")
    print(df["major"].value_counts())

    print("\n6. TOP 5 STUDENTS BY GPA")
    print("--------------------------------")
    print(
        df[["student_id", "major", "GPA"]]
        .sort_values(by="GPA", ascending=False)
        .head(5)
    )

    print("\n7. STUDENTS WITH LOW ATTENDANCE")
    print("--------------------------------")
    low_attendance = df[df["attendance_rate"] < 0.75]

    print("Students with attendance below 75%:", len(low_attendance))

    print("\n========== ANALYSIS COMPLETED ==========")


if __name__ == "__main__":
    display_dataset_info()