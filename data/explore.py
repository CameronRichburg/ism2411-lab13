# Reflection Questions
#
# 1. A boolean filter checks whether each row meets a
# condition. It keeps the rows where the condition is
# true and excludes the rows where it is false.
#
# 2. df["revenue"] returns a Series, while df[["revenue"]]
# returns a DataFrame with one column. This matters when
# performing operations that require a DataFrame instead
# of a Series.
#
# 3. I would choose pandas because it allows me to
# automate repetitive data analysis. Instead of manually
# filtering and sorting data in Excel, I can run the same
# Python script whenever new data becomes available.
import pandas as pd

# Exercise 1
print("Exercise 1")

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
print("Exercise 2")

south = df[df["region"] == "South"]

print(len(south))
print(south.head())

# Exercise 3
print("Exercise 3")

top_five = df.sort_values("revenue", ascending=False).head(5)

print(top_five)

# Exercise 4
print("Exercise 4")

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())