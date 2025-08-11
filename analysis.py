import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv", parse_dates=["date"])
df["total_sale"] = df["quantity"] * df["unit_price"]
df["month_name"] = df["date"].dt.strftime("%Y-%m")

monthly_sales = df.groupby("month_name")["total_sale"].sum().reset_index()
plt.figure(figsize=(8, 5))
plt.bar(monthly_sales["month_name"], monthly_sales["total_sale"], color="skyblue")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

category_sales = df.groupby("category")["total_sale"].sum().reset_index()
plt.figure(figsize=(6, 6))
plt.pie(category_sales["total_sale"], labels=category_sales["category"], autopct="%1.1f%%", startangle=140)
plt.title("Revenue Share by Category")
plt.tight_layout()
plt.show()

product_sales = (
    df.groupby("product")["total_sale"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)
plt.figure(figsize=(8, 5))
plt.barh(product_sales["product"], product_sales["total_sale"], color="lightgreen")
plt.title("Top 5 Products by Revenue")
plt.xlabel("Revenue (₹)")
plt.ylabel("Product")
plt.tight_layout()
plt.show()
