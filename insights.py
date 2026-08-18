def generate_insights(results):

    print("\n")
    print("=" * 60)
    print("BUSINESS INSIGHTS")
    print("=" * 60)


    # Q1 - Top Customer
    df = results["Q1 - Top Customers"]

    top_customer = df.iloc[0]

    print("\n1. TOP CUSTOMER")
    print(
        f"{top_customer['CompanyName']} "
        f"generated revenue of {top_customer['Revenue']:.2f}"
    )


    # Q2 - Highest Revenue Month
    df = results["Q2 - Monthly Revenue"]

    highest_month = df.loc[df["Revenue"].idxmax()]

    print("\n2. HIGHEST REVENUE MONTH")
    print(
        f"{highest_month['Month']} "
        f"generated the highest revenue of "
        f"{highest_month['Revenue']:.2f}"
    )


    # Q3 - Top Product
    df = results["Q3 - Top Products"]

    top_product = df.iloc[0]

    print("\n3. TOP PRODUCT")
    print(
        f"{top_product['ProductName']} "
        f"generated revenue of "
        f"{top_product['Revenue']:.2f}"
    )


    # Q4 - Top Category
    df = results["Q4 - Category Revenue"]

    top_category = df.iloc[0]

    print("\n4. TOP CATEGORY")
    print(
        f"{top_category['CategoryName']} "
        f"generated revenue of "
        f"{top_category['Revenue']:.2f}"
    )


    # Q5 - Inactive Customers
    df = results["Q5 - Inactive Customers"]

    inactive_count = len(df)

    print("\n5. INACTIVE CUSTOMERS")
    print(
        f"Total inactive customers: {inactive_count}"
    )


    # Q6 - Top Employee
    df = results["Q6 - Employee Orders"]

    top_employee = df.iloc[0]

    print("\n6. TOP EMPLOYEE")
    print(
        f"{top_employee['EmployeeName']} "
        f"handled the highest number of orders: "
        f"{top_employee['TotalOrders']}"
    )


    # Q7 - Top Country
    df = results["Q7 - Country Revenue"]

    top_country = df.iloc[0]

    print("\n7. TOP COUNTRY")
    print(
        f"{top_country['Country']} "
        f"generated revenue of "
        f"{top_country['Revenue']:.2f}"
    )


    # Q8 - Highest Average Order Value
    df = results["Q8 - Average Order Value"]

    highest_aov = df.loc[df["AverageOrderValue"].idxmax()]

    print("\n8. HIGHEST AVERAGE ORDER VALUE")
    print(
        f"{highest_aov['Month']} "
        f"had the highest average order value of "
        f"{highest_aov['AverageOrderValue']:.2f}"
    )


    print("\n" + "=" * 60)
    print("INSIGHT GENERATION COMPLETED")
    print("=" * 60)