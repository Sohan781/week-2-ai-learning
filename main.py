import pandas as pd
df = pd.read_csv("data.csv")


student_average = df.groupby("name")["grade"].mean().sort_values(ascending=False)
print(student_average)

subject_heighest_average=df.groupby("subject")["grade"].mean().sort_values(ascending=False)

student_average_min_max=df.groupby("name")["grade"].agg(["min", "max", "mean"])

student_size=df.groupby("name").size()

student_average_greater_than_85 = df.groupby("name").filter(lambda x: x["grade"].mean() > 85)

print(student_average)
print(subject_heighest_average)
print(student_average_min_max)
print(student_size)
print(student_average_greater_than_85)
