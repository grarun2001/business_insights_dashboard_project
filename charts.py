import matplotlib.pyplot as plt


def create_charts(results):

    # Q1 - Top Customers
    df = results["Q1 - Top Customers"]

    plt.figure(figsize=(10, 6))
    plt.bar(df["CompanyName"], df["Revenue"])
    plt.title("Top 10 Customers by Revenue")
    plt.xlabel("Customer")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("top_customers.png")
    plt.show()


    # Q2 - Monthly Revenue
    df = results["Q2 - Monthly Revenue"]

    plt.figure(figsize=(10, 6))
    plt.plot(df["Month"], df["Revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_revenue.png")
    plt.show()


    # Q3 - Top Products
    df = results["Q3 - Top Products"]

    plt.figure(figsize=(10, 6))
    plt.bar(df["ProductName"], df["Revenue"])
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("top_products.png")
    plt.show()


    # Q4 - Category Revenue
    df = results["Q4 - Category Revenue"]

    plt.figure(figsize=(10, 6))
    plt.bar(df["CategoryName"], df["Revenue"])
    plt.title("Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("category_revenue.png")
    plt.show()


    # Q6 - Employee Orders
    df = results["Q6 - Employee Orders"]

    plt.figure(figsize=(10, 6))
    plt.bar(df["EmployeeName"], df["TotalOrders"])
    plt.title("Orders Handled by Employees")
    plt.xlabel("Employee")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("employee_orders.png")
    plt.show()


    # Q7 - Country Revenue
    df = results["Q7 - Country Revenue"]

    plt.figure(figsize=(10, 6))
    plt.bar(df["Country"], df["Revenue"])
    plt.title("Revenue by Country")
    plt.xlabel("Country")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("country_revenue.png")
    plt.show()


    # Q8 - Average Order Value
    df = results["Q8 - Average Order Value"]

    plt.figure(figsize=(10, 6))
    plt.plot(
        df["Month"],
        df["AverageOrderValue"],
        marker="o"
    )

    plt.title("Average Order Value by Month")
    plt.xlabel("Month")
    plt.ylabel("Average Order Value")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("average_order_value.png")
    plt.show()