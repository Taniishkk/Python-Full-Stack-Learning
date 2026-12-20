import pandas as pd
import numpy as np

n = int(input("Enter number of records: "))

names = []
ages = []
marks = []

for i in range(n):
    name = input("Enter name: ")
    age = input("Enter age (or blank): ")
    mark = input("Enter marks (or blank): ")

    names.append(name)
    ages.append(float(age) if age != "" else np.nan)
    marks.append(float(mark) if mark != "" else np.nan)

df = pd.DataFrame({
    "Name": names,
    "Age": ages,
    "Marks": marks
})

df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Marks"].fillna(df["Marks"].median(), inplace=True)

df.drop_duplicates(inplace=True)

print(df)