
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 5
# Question No: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Student dataset: 20 students and 5 subjects
data = {
    "Name": [
        "Amit", "Priya", "Rahul", "Neha", "Rohan",
        "Anjali", "Karan", "Sneha", "Vikas", "Pooja",
        "Arjun", "Meena", "Riya", "Ravi", "Simran",
        "Manish", "Kavya", "Deepak", "Nisha", "Varun"
    ],
    "Python": [
        85, 92, 65, 78, 45, 88, 55, 95, 35, 81,
        72, 90, 84, 67, 93, 58, 76, 82, 89, 70
    ],
    "Maths": [
        78, 88, 72, 80, 40, 91, 60, 96, 38, 85,
        75, 87, 82, 69, 90, 55, 79, 84, 92, 73
    ],
    "English": [
        90, 85, 68, 75, 50, 89, 62, 94, 42, 88,
        79, 91, 86, 71, 95, 60, 80, 83, 87, 76
    ],
    "Science": [
        82, 95, 70, 83, 48, 92, 58, 97, 30, 84,
        77, 89, 85, 65, 91, 57, 78, 86, 93, 72
    ],
    "Computer": [
        95, 98, 75, 88, 55, 96, 65, 99, 40, 90,
        82, 94, 92, 73, 97, 62, 85, 89, 96, 78
    ]
}

df = pd.DataFrame(data)

subjects = [
    "Python", "Maths", "English", "Science", "Computer"
]

# Calculate subject averages
subject_avg = df[subjects].mean()

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Grade categories
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df.to_string(index=False))

print("\n===== SUBJECT AVERAGES =====")
print(subject_avg)

# Chart 1: Bar chart of subject averages
plt.figure(figsize=(9, 6))

bars = plt.bar(
    subjects,
    subject_avg,
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig("Unit_5/subject_averages.png", dpi=300)
plt.close()

# Chart 2: Grade distribution pie chart
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

plt.figure(figsize=(8, 6))

explode = [0.1, 0, 0, 0, 0]

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()

plt.savefig("Unit_5/grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Histogram of percentages
plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    label="Students"
)

plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig("Unit_5/percentage_histogram.png", dpi=300)
plt.close()

# Save student report
df.to_csv("Unit_5/student_performance.csv", index=False)

print("\nAll three charts saved successfully!")
print("Student report saved successfully!")
