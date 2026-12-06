CREATE VIEW [dbo].[TotalRevenue] AS SELECT d.[Year] as Yearly,
Sum(s.SalesTotal) as Revenue
FROM FactSalesOrder as s JOIN DimDate as d
ON s.SalesOrderDateKey = d.DateKey
GROUP BY d.[Year]

GO