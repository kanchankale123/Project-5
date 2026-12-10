CREATE VIEW [dbo].[YearlyRevenue] AS select d.[Year] as yearly,
sum(s.SalesTotal) as Revenue
FROM FactSalesOrder as s JOIN DimDate as d
on s.SalesOrderDateKey = d.DateKey
GROUP BY d.[Year]

GO