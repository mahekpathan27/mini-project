import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt # Step 1: Load the dataset

print("\ntask1:Load the dataset:")

df = pd.read_csv("retail_sales_customer_behaviour.csv")
# Step 2: Preview the dataset
print("\ntask2:Preview the dataset: ")
print(df.head())

# Step 3: Inspect the dataset

print("\ntask3: Inspect the dataset:")
print("Dataset shape:", df.shape)
print(df.head())

print("column;",list(df.columns))

df.info();

print("\nData types:\n",df.dtypes)
#4:explore product categories

print("\ntask4:explore product categories: ")
print(df["product_category"].value_counts())
print(list(df.groupby("product_category")))
total_amount=(df.groupby("product_category") .count())
print(total_amount)
#5 explore payment preferences
print("\ntask5 :explore payment preferences: ")
payment_count=df["payment_mode"].value_counts()
print(payment_count)
print("most used payment method:",payment_count)
#6 descriptive statics
print("\ntask6 : descriptive statics:")
column = ["customer_age", "quantity", "unit_price",
        "total_amount", "satisfaction_rating", "delivery_days"]

statics = pd.DataFrame({
    "mean": df[column].mean(),
    "median": df[column].median(),
    "mode": df[column].mode().iloc[0],
    "min": df[column].min(),
    "max": df[column].max(),
})
print(statics)
print(df[column].describe())
#7 Sales by product category

print("\ntask 7  :Sales by product category:")
category_sales = (df.groupby("product_category")["total_amount"]
        .agg(transaction_count="count",
             total_sales="sum",
             avg_amount="mean")
        .sort_values("total_sales", ascending=False))
print(category_sales)
print("Highest sales category:",
      category_sales["total_sales"])
#8 city_wise sales analysis
print("\ntask 8: city_wise sales analysis : ")

city_sales = (df.groupby("city")["total_amount"]
                .agg(total_sales="sum", avg_amount="mean")
                .sort_values("total_sales", ascending=False))
print(city_sales)
# 9:customer satisfacion categories
print("\ntask 9: customer satisfacion categories : ")
df["satisfaction_level"] = pd.cut(
    df["satisfaction_rating"],
    bins=[0, 2, 3, 5],
    labels=["Low", "Moderate", "High"],
)


 
