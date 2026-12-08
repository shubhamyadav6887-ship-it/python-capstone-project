# STUDENT GRADE AND PERFORMANCE ANALYTICS

# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Create Dataset
data = {
    'Student_ID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Name': ['Aarav', 'Riya', 'Rahul', 'Priya', 'Aman',
             'Sneha', 'Karan', 'Ananya', 'Arjun', 'Neha'],
    'Maths': [85, 72, 45, 90, 65, 88, 55, 78, 92, 60],
    'Python': [90, 80, 50, 95, 70, 85, 60, 82, 96, 65],
    'Data_Science': [88, 75, 48, 92, 68, 90, 58, 80, 94, 62],
    'Computer_Science': [92, 78, 55, 94, 72, 87, 62, 85, 91, 67],
    'Web_Development': [80, 85, 60, 89, 75, 92, 65, 88, 95, 70]
}

df = pd.DataFrame(data)

subjects = ['Maths', 'Python', 'Data_Science',
            'Computer_Science', 'Web_Development']

# 3. Inspect Data
print(df)
print("Shape:", df.shape)
df.info()
print("Missing Values:\n", df.isnull().sum())
print("Preview:\n", df.head())

# 4. Calculate Total Marks and Percentage
df['Total_Marks'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total_Marks'] / len(subjects)

# 5. Calculate Grades
def calculate_grade(p):
    if p >= 90:
        return 'A+'
    elif p >= 80:
        return 'A'
    elif p >= 70:
        return 'B'
    elif p >= 60:
        return 'C'
    elif p >= 50:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(calculate_grade)
df['Result'] = np.where(df['Percentage'] >= 40, 'Pass', 'Fail')

print(df[['Name', 'Total_Marks', 'Percentage', 'Grade', 'Result']])

# 6. Top 5 Students
top_students = df.sort_values(
    by='Percentage', ascending=False
).head(5)

print("Top Students:\n",
      top_students[['Name', 'Percentage', 'Grade']])

# 7. Subject Averages
subject_average = df[subjects].mean()
print("Subject Average:\n", subject_average)

# 8A. Percentage Comparison
plt.figure(figsize=(10, 5))
plt.bar(df['Name'], df['Percentage'])
plt.title('Student Performance Analysis')
plt.xlabel('Students')
plt.ylabel('Percentage')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 8B. Subject Average Chart
plt.figure(figsize=(9, 5))
sns.barplot(x=subject_average.index, y=subject_average.values)
plt.title('Subject-wise Average Performance')
plt.xlabel('Subjects')
plt.ylabel('Average Marks')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# 8C. Grade Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='Grade',
              order=['A+', 'A', 'B', 'C', 'D', 'F'])
plt.title('Student Grade Distribution')
plt.xlabel('Grades')
plt.ylabel('Number of Students')
plt.tight_layout()
plt.show()

# 8D. Correlation Heatmap
plt.figure(figsize=(9, 6))
sns.heatmap(df[subjects].corr(), annot=True, cmap='coolwarm')
plt.title('Subject Performance Correlation')
plt.tight_layout()
plt.show()

# 9. Students Below 60%
weak_students = df[df['Percentage'] < 60]

print("Students Needing Further Review:\n",
      weak_students[['Name', 'Percentage', 'Grade']])

# 10. Summary Metrics
print("Overall Average:", round(df['Percentage'].mean(), 2))
print("Highest Percentage:", df['Percentage'].max())
print("Lowest Percentage:", df['Percentage'].min())
print("Pass Count:", (df['Result'] == 'Pass').sum())
print("Fail Count:", (df['Result'] == 'Fail').sum())

# 11. Export CSV
df.to_csv('Student_Performance_Report.csv', index=False)

print("CSV Report Generated Successfully!")