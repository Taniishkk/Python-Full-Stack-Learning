import pandas as pd

n = int(input("Enter number of records: "))

names = []
marks = []
ages = []

for i in range(n):
    names.append(input("Enter name: "))
    marks.append(int(input("Enter marks: ")))
    ages.append(int(input("Enter age: ")))

df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Age": ages
})

print(df.describe())

col = input("Enter column to sort by: ")
sorted_df = df.sort_values(by=col)

print(sorted_df)