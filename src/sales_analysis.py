# =====================================
# 1. Import Libraries
# =====================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 2. Load Data
# =====================================

# داده‌های خام پروژه در حال حاضر مستقیماً در کد تعریف شده‌اند.
data = {
    "order_id": [201, 202, 203, 204, 204, 206, 207, 208, 209, 210],
    "product": [
        "Laptop", "Mouse", "Phone", "Book", "Book",
        None, "Laptop", "Mouse", "Keyboard", "Phone"
    ],
    "category": [
        "Electronics", "Accessories", "Electronics",
        "Education", "Education", "Accessories",
        "Electronics", "Accessories", "Accessories", "Electronics"
    ],
    "price": [
        45000000, 500000, 25000000, 800000, 800000,
        500000, -100, 500000, 1200000, 25000000
    ],
    "quantity": [2, 5, 1, 3, 3, 4, 2, 0, 2, -1],
    "city": [
        "Tehran", "tehran", "Shiraz", "Isfahan", "Isfahan",
        None, "TEHRAN", "Shiraz", "Tabriz", "shiraz"
    ]
}

df = pd.DataFrame(data)
df.to_csv("data/raw_sales.csv", index=False)
# =====================================
# 3. Initial Data Inspection
# =====================================

print(df)
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["order_id"].duplicated().sum())
duplicate_ids=df.duplicated(subset="order_id",keep=False)
print(df[duplicate_ids])
print(df.isnull())

# =====================================
# 4. Data Cleaning
# =====================================

clean_df=df.copy()
clean_df=clean_df.drop_duplicates()
clean_df["product"]=clean_df["product"].fillna("Unknown")
clean_df["city"]=clean_df["city"].fillna("Unknown")
clean_df["city"]=clean_df["city"].str.strip().str.lower()
clean_df["invalid_price"]=clean_df["price"]<=0
clean_df["invalid_quantity"]=clean_df["quantity"]<=0

print(clean_df.isnull().sum())
clean_df.to_csv("data/cleaned_sales.csv", index=False)
# =====================================
# 5. Data Quality Checks and Reports
# =====================================

problem_orders=clean_df[
    (clean_df["invalid_price"]) |
    (clean_df["invalid_quantity"])
]

quality_report={
    "total_orders":len(clean_df),
    "invalid_prices":clean_df["invalid_price"].sum(),
    "invalid_quantities":clean_df["invalid_quantity"].sum(),
    "problem_orders":len(problem_orders)
}

valid_orders=clean_df[
    (clean_df["invalid_price"]==False)&
    (clean_df["invalid_quantity"]==False)
]
print(valid_orders)
print(len(valid_orders))

# =====================================
# 6. Create Final Analysis Dataset
# =====================================

final_orders=clean_df[
    (clean_df["price"]>0)&
    (clean_df["quantity"]>0)&
    (clean_df["product"]!="Unknown")&
    (clean_df["city"]!="unknown")
]
print(final_orders)
print(len(final_orders))

print("Raw data:", df.shape)
print("Cleaned data:", clean_df.shape)
print("Final data:", final_orders.shape)

final_report={
    "total_raw_rows":len(df),
    "cleaned_data_row":len(clean_df),
    "deleted_duplicated_rows":len(df)-len(clean_df),
    "invalid_price":clean_df["invalid_price"].sum(),
    "invalid_quantity":clean_df["invalid_quantity"].sum(),
    "total_final_orders":len(final_orders)
}
print(final_report)


report_df = pd.DataFrame.from_dict(
    final_report,
    orient="index",
    columns=["value"]
)

report_df = report_df.rename_axis("metric").reset_index()
print(report_df)

report_df.to_csv("reports/data_quality_report.csv", index=False)

check_report=pd.read_csv("reports/data_quality_report.csv")
print(check_report)

# =====================================
# 7. Sales Analysis
# =====================================

# محاسبه درآمد هر ردیف سفارش
final_orders=final_orders.copy()
final_orders["revenue"]=final_orders["price"]*final_orders["quantity"]
print(final_orders[["product", "price", "quantity", "city", "revenue"]])


product_revenue=final_orders.groupby("product")["revenue"].sum()
print(product_revenue)
high_end_product=product_revenue.idxmax()
print(high_end_product)
high_end_revenue=product_revenue.max()
print(high_end_revenue)
low_end_product=product_revenue.idxmin()
low_end_revenue=product_revenue.min()

city_revenue=final_orders.groupby("city")["revenue"].sum()
print(city_revenue)
high_income_city=city_revenue.idxmax()
low_income_city=city_revenue.idxmin()
lowest_highest_income=city_revenue.agg(["max","min"])


category_revenue=final_orders.groupby("category")["revenue"].sum()
print(category_revenue)

category_report=final_orders.groupby("category")[["revenue","quantity"]].sum()
print(category_report)

sorted_category_report=category_report.sort_values(by="revenue",ascending=False)

final_category_report=final_orders.groupby("category").agg(
    total_revenue=("revenue","sum"),
    total_quantity=("quantity","sum"),
    average_price=("price","mean")
)
total_category_revenue=category_revenue.sum()
final_category_report["revenue_percentage"]=(category_revenue/total_category_revenue)*100
print(final_category_report)

final_city_report=final_orders.groupby("city").agg(
    total_revenue=("revenue","sum"),
    total_quantity=("quantity","sum"),
    average_price=("price","mean")
)

total_city_revenue=city_revenue.sum()
final_city_report["revenue_percentage"]=(city_revenue/total_city_revenue)*100
print(final_city_report)

product_ranking=product_revenue.sort_values(ascending=False)
ranked_product=product_ranking.rank(ascending=False,method="dense")
print(ranked_product)

final_product_report=pd.DataFrame({
    "revenue":product_revenue,
    "rank":ranked_product
}).sort_values(by="rank",ascending=True)
print(final_product_report)
####################################################

# =====================================
# 8. Data Visualization
# =====================================

# نمودار درآمد محصولات 
sorted_product_revenue=product_revenue.sort_values(ascending=False)
bars=plt.bar(sorted_product_revenue.index,sorted_product_revenue)
plt.bar_label(bars)
plt.title("Revenue by Product")
plt.xlabel("product")
plt.ylabel("revenue")
plt.xticks(rotation=45)
plt.savefig("visualizations/product_revenue.png", bbox_inches="tight")
plt.show()

#سهم درامد از دسته بندی ها
bars1=plt.bar(final_category_report.index,final_category_report["revenue_percentage"])
plt.bar_label(bars1)
plt.title("Revenue Share by Category")
plt.xlabel("category")
plt.ylabel("revenue percentage")
plt.savefig("visualizations/category_revenue.png", bbox_inches="tight")
plt.show()

#نمودار درامد شهرها
bars2=plt.bar(final_city_report.index,final_city_report["revenue_percentage"])
plt.bar_label(bars2)
plt.title("Revenue Share by City")
plt.xlabel("City")
plt.ylabel("Revenue Percentage")
plt.savefig("visualizations/city_revenue.png", bbox_inches="tight")
plt.show()

#مقایسه درامد وتعداد فروش محصولات
fig, axes = plt.subplots(1, 2)
axes[0].bar(final_orders["product"],final_orders["revenue"])
axes[0].set_title("Revenue by Product")
axes[0].set_xlabel("Product")
axes[0].set_ylabel("Revenue")

axes[1].bar(final_orders["product"],final_orders["quantity"])
axes[1].set_title("Quantity by Product")
axes[1].set_xlabel("Product")
axes[1].set_ylabel("Quantity")
plt.tight_layout()
plt.show()

