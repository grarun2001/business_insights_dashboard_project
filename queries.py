# Q1 - Top 10 Customers by Revenue

query_1 = """
SELECT
    c.CustomerID,
    c.CompanyName,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)),
        2
    ) AS Revenue
FROM Customers c
JOIN Orders o
    ON c.CustomerID = o.CustomerID
JOIN OrderDetails od
    ON o.OrderID = od.OrderID
GROUP BY c.CustomerID, c.CompanyName
ORDER BY Revenue DESC
LIMIT 10;
"""


# Q2 - Monthly Revenue Trend

query_2 = """
SELECT
    strftime('%Y-%m', o.OrderDate) AS Month,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)),
        2
    ) AS Revenue
FROM Orders o
JOIN OrderDetails od
    ON o.OrderID = od.OrderID
WHERE o.OrderDate IS NOT NULL
GROUP BY Month
ORDER BY Month;
"""


# Q3 - Top 10 Products by Revenue

query_3 = """
SELECT
    p.ProductID,
    p.ProductName,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)),
        2
    ) AS Revenue
FROM Products p
JOIN OrderDetails od
    ON p.ProductID = od.ProductID
GROUP BY p.ProductID, p.ProductName
ORDER BY Revenue DESC
LIMIT 10;
"""


# Q4 - Revenue by Category

query_4 = """
SELECT
    cat.CategoryName,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)),
        2
    ) AS Revenue
FROM Categories cat
JOIN Products p
    ON cat.CategoryID = p.CategoryID
JOIN OrderDetails od
    ON p.ProductID = od.ProductID
GROUP BY cat.CategoryID, cat.CategoryName
ORDER BY Revenue DESC;
"""


# Q5 - Inactive Customers

query_5 = """
SELECT
    c.CustomerID,
    c.CompanyName,
    MAX(o.OrderDate) AS LastOrderDate
FROM Customers c
LEFT JOIN Orders o
    ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.CompanyName
HAVING LastOrderDate IS NULL
    OR LastOrderDate < (
        SELECT MAX(OrderDate)
        FROM Orders
    )
ORDER BY LastOrderDate;
"""


# Q6 - Employees by Number of Orders

query_6 = """
SELECT
    e.EmployeeID,
    e.FirstName || ' ' || e.LastName AS EmployeeName,
    COUNT(o.OrderID) AS TotalOrders
FROM Employees e
LEFT JOIN Orders o
    ON e.EmployeeID = o.EmployeeID
GROUP BY e.EmployeeID, EmployeeName
ORDER BY TotalOrders DESC;
"""


# Q7 - Revenue by Customer Country

query_7 = """
SELECT
    c.Country,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)),
        2
    ) AS Revenue
FROM Customers c
JOIN Orders o
    ON c.CustomerID = o.CustomerID
JOIN OrderDetails od
    ON o.OrderID = od.OrderID
GROUP BY c.Country
ORDER BY Revenue DESC;
"""


# Q8 - Average Order Value by Month

query_8 = """
SELECT
    strftime('%Y-%m', o.OrderDate) AS Month,
    ROUND(
        SUM(od.UnitPrice * od.Quantity * (1 - od.Discount))
        / COUNT(DISTINCT o.OrderID),
        2
    ) AS AverageOrderValue
FROM Orders o
JOIN OrderDetails od
    ON o.OrderID = od.OrderID
WHERE o.OrderDate IS NOT NULL
GROUP BY Month
ORDER BY Month;
"""


# Store all queries

queries = {
    "Q1 - Top Customers": query_1,
    "Q2 - Monthly Revenue": query_2,
    "Q3 - Top Products": query_3,
    "Q4 - Category Revenue": query_4,
    "Q5 - Inactive Customers": query_5,
    "Q6 - Employee Orders": query_6,
    "Q7 - Country Revenue": query_7,
    "Q8 - Average Order Value": query_8,
}