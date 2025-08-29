-- Create table for raw sales
CREATE TABLE sales_raw (
    OrderID INT,
    OrderDate DATETIME,
    Region VARCHAR(20),
    Category VARCHAR(50),
    Product VARCHAR(50),
    Quantity INT,
    UnitPrice DECIMAL(10,2),
    Discount DECIMAL(5,3),
    CustomerID INT,
    CostPerUnit DECIMAL(10,2)
);

-- Basic cleaning and enrichment view
CREATE VIEW sales_cleaned AS
SELECT
  OrderID,
  OrderDate,
  Region,
  Category,
  Product,
  Quantity,
  UnitPrice,
  Discount,
  CustomerID,
  CostPerUnit,
  (Quantity * UnitPrice) AS GrossSales,
  (Quantity * UnitPrice) * (1 - IFNULL(Discount, 0)) AS NetSales,
  (Quantity * CostPerUnit) AS Cost,
  ((Quantity * UnitPrice) * (1 - IFNULL(Discount, 0)) - (Quantity * CostPerUnit)) AS Profit,
  YEAR(OrderDate) AS Year,
  MONTH(OrderDate) AS Month
FROM sales_raw
WHERE Quantity > 0 AND UnitPrice > 0 AND CostPerUnit > 0;

-- Monthly aggregation
CREATE VIEW monthly_sales AS
SELECT
  DATE_FORMAT(OrderDate, '%Y-%m') AS YearMonth,
  SUM(NetSales) AS MonthlySales,
  SUM(Profit) AS MonthlyProfit,
  COUNT(*) AS Orders,
  COUNT(DISTINCT CustomerID) AS Customers
FROM sales_cleaned
GROUP BY 1
ORDER BY 1;
