import pandas as pd
import os

file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "ecommerce_sales.csv"
)

df = pd.read_csv(file_path)

print(df.head())
print(df.shape)

print(df.columns)

print(df.info())
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print(df["Order_Date"].dtype)
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())
print(df.describe())
print(df["Product_Category"].value_counts())

print(df["Order_Status"].value_counts())

print(df["Sales_Channel"].value_counts())
print("City-wise Orders:")
print(df["City"].value_counts())

print("\nPayment Method-wise Orders:")
print(df["Payment_Method"].value_counts())
print("Total Orders:", df["Order_ID"].nunique())

print("Total Sales:", df["Total_Amount_INR"].sum())

print("Total Quantity Sold:", df["Quantity"].sum())

print("Average Order Value:", df["Total_Amount_INR"].mean())
# KPI 1: Count total unique orders
# nunique() duplicate Order IDs ko count nahi karta
print("Total Orders:", df["Order_ID"].nunique())


# KPI 2: Calculate total sales
# sum() sabhi orders ki total amount add karta hai
print("Total Sales:", df["Total_Amount_INR"].sum())


# KPI 3: Calculate total quantity sold
# sum() se total products sold pata chalte hain
print("Total Quantity Sold:", df["Quantity"].sum())


# KPI 4: Calculate Average Order Value (AOV)
# mean() average order amount calculate karta hai
print("Average Order Value:", df["Total_Amount_INR"].mean())\
# Order Status Analysis
# Har order status ki frequency count karenge

status_count = df["Order_Status"].value_counts()

# Display order status counts
print("\nOrder Status Analysis:")
print(status_count)


# Calculate percentage of each order status
# normalize=True percentage ko decimal mein deta hai
# multiply by 100 se percentage milega

status_percentage = df["Order_Status"].value_counts(normalize=True) * 100

print("\nOrder Status Percentage:")
print(status_percentage.round(2))
# Sales Channel Analysis

# Count orders for each sales channel
channel_count = df["Sales_Channel"].value_counts()

# Display channel-wise order count
print("\nSales Channel Analysis:")
print(channel_count)


# Calculate percentage of orders from each channel
channel_percentage = df["Sales_Channel"].value_counts(normalize=True) * 100

# Display percentage rounded to 2 decimal places
print("\nSales Channel Percentage:")
print(channel_percentage.round(2))
# Sales Channel Analysis

# Count orders for each sales channel
channel_count = df["Sales_Channel"].value_counts()

# Display channel-wise order count
print("\nSales Channel Analysis:")
print(channel_count)


# Calculate percentage of orders from each channel
channel_percentage = df["Sales_Channel"].value_counts(normalize=True) * 100

# Display percentage rounded to 2 decimal places
print("\nSales Channel Percentage:")
print(channel_percentage.round(2))
# Customer Analysis

# Count total unique customers
# nunique() counts each customer only once

total_customers = df["Customer_ID"].nunique()

# Display total unique customers
print("\nTotal Unique Customers:", total_customers)
# Order Status KPIs

# Count delivered orders
delivered_orders = (df["Order_Status"] == "Delivered").sum()

# Count cancelled orders
cancelled_orders = (df["Order_Status"] == "Cancelled").sum()

# Count returned orders
returned_orders = (df["Order_Status"] == "Returned").sum()

# Display all order status KPIs
print("\nOrder Status KPIs:")
print("Delivered Orders:", delivered_orders)
print("Cancelled Orders:", cancelled_orders)
print("Returned Orders:", returned_orders)
# Calculate Order Delivery Rate

# Count total orders
total_orders = df["Order_ID"].nunique()

# Count delivered orders
delivered_orders = (df["Order_Status"] == "Delivered").sum()

# Calculate delivery rate in percentage
delivery_rate = (delivered_orders / total_orders) * 100

# Display delivery rate
print("\nOrder Delivery Rate:", round(delivery_rate, 2), "%")
# Calculate Order Cancellation Rate

# Count total unique orders
total_orders = df["Order_ID"].nunique()

# Count cancelled orders
cancelled_orders = (df["Order_Status"] == "Cancelled").sum()

# Calculate cancellation rate in percentage
cancellation_rate = (cancelled_orders / total_orders) * 100

# Display cancellation rate
print("\nOrder Cancellation Rate:", round(cancellation_rate, 2), "%")
# Calculate Order Return Rate

# Count total unique orders
total_orders = df["Order_ID"].nunique()

# Count returned orders
returned_orders = (df["Order_Status"] == "Returned").sum()

# Calculate return rate in percentage
return_rate = (returned_orders / total_orders) * 100

# Display return rate
print("\nOrder Return Rate:", round(return_rate, 2), "%")
# Average Discount Analysis

# Calculate average discount percentage across all orders
average_discount = df["Discount_Percent"].mean()

# Display average discount
print("\nAverage Discount:", round(average_discount, 2), "%")
# Total Discount Analysis

# Add all discount amounts from every order
total_discount = df["Discount_Amount_INR"].sum()

# Display total discount amount
print("\nTotal Discount Amount: ₹", round(total_discount, 2))
# Total Shipping Amount Analysis

# Add shipping charges from all orders
total_shipping = df["Shipping_Amount_INR"].sum()

# Display total shipping amount
print("\nTotal Shipping Amount: ₹", round(total_shipping, 2))
# Average Quantity per Order

# Calculate total quantity of products sold
total_quantity = df["Quantity"].sum()

# Count total unique orders
total_orders = df["Order_ID"].nunique()

# Calculate average quantity per order
average_quantity = total_quantity / total_orders

# Display average quantity
print("\nAverage Quantity per Order:", round(average_quantity, 2))
# Average Shipping Amount per Order

# Calculate total shipping amount
total_shipping = df["Shipping_Amount_INR"].sum()

# Count total unique orders
total_orders = df["Order_ID"].nunique()

# Calculate average shipping amount per order
average_shipping = total_shipping / total_orders

# Display average shipping amount
print("\nAverage Shipping per Order: ₹", round(average_shipping, 2))
# City-wise Sales Analysis

# Group all orders according to city
# Calculate total sales for each city

city_sales = df.groupby("City")["Total_Amount_INR"].sum()

# Sort cities from highest sales to lowest sales
city_sales = city_sales.sort_values(ascending=False)

# Display city-wise sales
print("\nCity-wise Total Sales:")
print(city_sales)
# City-wise Order Count Analysis

# Group data by city and count unique orders
city_orders = df.groupby("City")["Order_ID"].nunique()

# Sort cities by order count (highest to lowest)
city_orders = city_orders.sort_values(ascending=False)

# Display city-wise order count
print("\nCity-wise Order Count:")
print(city_orders)
# Category-wise Sales Analysis

# Group data according to product category
# Calculate total sales for each category
category_sales = df.groupby("Product_Category")["Total_Amount_INR"].sum()

# Arrange categories from highest sales to lowest sales
category_sales = category_sales.sort_values(ascending=False)

# Display category-wise sales
print("\nCategory-wise Total Sales:")
print(category_sales)
# Category-wise Quantity Analysis

# Group data by product category
# Calculate total quantity sold in each category
category_quantity = df.groupby("Product_Category")["Quantity"].sum()

# Sort categories from highest quantity to lowest
category_quantity = category_quantity.sort_values(ascending=False)

# Display category-wise quantity
print("\nCategory-wise Quantity Sold:")
print(category_quantity)
# Product-wise Sales Analysis

# Group data by product name
# Calculate total sales generated by each product
product_sales = df.groupby("Product_Name")["Total_Amount_INR"].sum()

# Sort products from highest sales to lowest sales
product_sales = product_sales.sort_values(ascending=False)

# Display top 10 products by sales
print("\nTop 10 Products by Sales:")
print(product_sales.head(10))
# Monthly Sales Analysis

# Extract month from Order Date
# dt.to_period("M") converts dates into year-month format
df["Month"] = df["Order_Date"].dt.to_period("M")

# Group data month-wise and calculate total sales
monthly_sales = df.groupby("Month")["Total_Amount_INR"].sum()

# Display monthly sales
print("\nMonthly Sales Analysis:")
print(monthly_sales)
# Monthly Order Count Analysis

# Group orders month-wise and count unique orders
monthly_orders = df.groupby("Month")["Order_ID"].nunique()

# Display monthly order count
print("\nMonthly Order Count:")
print(monthly_orders)
# Monthly Average Order Value Analysis

# Group orders month-wise and calculate average order amount
monthly_aov = df.groupby("Month")["Total_Amount_INR"].mean()

# Display monthly average order value
print("\nMonthly Average Order Value:")
print(monthly_aov.round(2))
# Payment Method Analysis

# Count orders by payment method
payment_analysis = df.groupby("Payment_Method")["Order_ID"].nunique()

print("\nPayment Method Analysis:")
print(payment_analysis)
# Sales Channel Analysis

# Count unique orders for each sales channel
channel_analysis = df.groupby("Sales_Channel")["Order_ID"].nunique()

print("\nSales Channel Analysis:")
print(channel_analysis)
# Customer Analysis

# Count orders placed by each customer
customer_orders = df.groupby("Customer_ID")["Order_ID"].nunique()

# Display top 10 customers by order count
print("\nTop 10 Customers:")
print(customer_orders.sort_values(ascending=False).head(10))
# Customer Spending Analysis

# Calculate total spending by each customer
customer_spending = df.groupby("Customer_ID")["Total_Amount_INR"].sum()

# Display top 10 spending customers
print("\nTop 10 Customers by Spending:")
print(customer_spending.sort_values(ascending=False).head(10))
# City-wise Sales Chart
import matplotlib.pyplot as plt

city_sales.plot(kind="bar", figsize=(8, 5))

plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Total Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart in visualizations folder
plt.savefig("visualizations/city_sales.png")
plt.show()
plt.savefig("visualizations/city_sales.png")
plt.show()
# Chart 2: Category-wise Sales

category_sales.plot(kind="bar", figsize=(8, 5))

plt.title("Category-wise Sales Analysis")
plt.xlabel("Product Category")
plt.ylabel("Total Sales (INR)")
plt.xticks(rotation=30)
plt.tight_layout()

# Save chart
plt.savefig("visualizations/category_sales.png")
plt.show()
# Chart 3: Monthly Sales Trend

monthly_sales.plot(kind="line", marker="o", figsize=(9, 5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales (INR)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

# Save chart
plt.savefig("visualizations/monthly_sales.png")
plt.show()
# Chart 4: Payment Method Analysis

payment_analysis.plot(kind="pie", autopct="%1.1f%%", figsize=(7, 7))

plt.title("Orders by Payment Method")
plt.ylabel("")

# Save chart
plt.savefig("visualizations/payment_method.png")
plt.show()
# Chart 5: Order Status Analysis

df["Order_Status"].value_counts().plot(
    kind="bar",
    figsize=(7, 5)
)

plt.title("Order Status Analysis")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()

# Save chart
plt.savefig("visualizations/order_status.png")
plt.show()
# Save cleaned dataset
df.to_csv("cleaned_data/cleaned_ecommerce_sales.csv", index=False)
# E-Commerce Business Insights

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Highest Revenue City
city_sales = df.groupby("City")["Total_Amount_INR"].sum()
print("\n1. Highest Revenue City:")
print(city_sales.idxmax(), "-", round(city_sales.max(), 2))

# 2. Best Performing Product Category
category_sales = df.groupby("Product_Category")["Total_Amount_INR"].sum()
print("\n2. Best Product Category:")
print(category_sales.idxmax(), "-", round(category_sales.max(), 2))

# 3. Most Popular Payment Method
payment = df["Payment_Method"].value_counts()
print("\n3. Most Popular Payment Method:")
print(payment.idxmax(), "-", payment.max(), "orders")

# 4. Most Used Sales Channel
channel = df["Sales_Channel"].value_counts()
print("\n4. Most Used Sales Channel:")
print(channel.idxmax(), "-", channel.max(), "orders")

# 5. Most Popular Product
product = df.groupby("Product_Name")["Quantity"].sum()
print("\n5. Most Popular Product:")
print(product.idxmax(), "-", product.max(), "units sold")

# 6. Total Revenue
print("\n6. Total Revenue:")
print(round(df["Total_Amount_INR"].sum(), 2))

print("\n========== END OF INSIGHTS ==========")
