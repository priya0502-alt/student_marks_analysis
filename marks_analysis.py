import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load CSV file
marks_df = pd.read_csv("marks_data.csv")

print("\nStudent Marks Table:\n")
print(marks_df)

# Step 2: Subject-wise analysis
subjects = marks_df.columns[1:]

print("\nSubject Wise Analysis:\n")

for subject in subjects:
    print(subject)
    print("Average:", marks_df[subject].mean())
    print("Maximum:", marks_df[subject].max())
    print("Minimum:", marks_df[subject].min())
    print("----------------------")

# Step 3: Total marks calculation
marks_df["Total_Marks"] = marks_df[subjects].sum(axis=1)

# Step 4: Bar chart comparison
plt.figure()
plt.bar(marks_df["Name"], marks_df["Total_Marks"])
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.title("Student Performance Comparison")
plt.show()