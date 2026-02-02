import pandas as pd

print("Reading raw file...")

df = pd.read_csv("data/raw_sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"])
df["profit"] = df["sales"] - df["cost"]

print("Saving clean file...")

df.to_csv("data/clean_sales.csv", index=False)

print("clean_sales.csv created successfully!")
