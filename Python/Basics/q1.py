import pandas as pd 

data = {
    "Name": ["A","B","C","D","E","F"],
    "Marks": [45,78,88,60,34,80]
}

df = pd.DataFrame(data)
print(df[df["Marks"]>=60])
print(df[df["Name"]=="C"]["Marks"].values[0])
df["Result"] = [ "Fail"if m < 50 else "Pass" for m in df["Marks"]]

print(df)
print(df.head())