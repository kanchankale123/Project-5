# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "011d2035-3647-48a4-a302-58dd166b6ba3",
# META       "default_lakehouse_name": "lake28nov",
# META       "default_lakehouse_workspace_id": "b0d38060-fb16-4da4-843a-4313f8f15f4e",
# META       "known_lakehouses": [
# META         {
# META           "id": "011d2035-3647-48a4-a302-58dd166b6ba3"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # Welcome to first demo of Spark Notebook
# # Let's analyze lakehouse data with apache spark

# CELL ********************

df = spark.read.format("csv").option("header","false").load("Files/orders/2019.csv")
# df now is a Spark DataFrame containing CSV data from "Files/orders/2019.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.types import *
headerschema = StructType([
    StructField ("SalesOrderNumber", StringType()),
    StructField ("SalesOrderLineNumber", IntegerType()),
    StructField ("OrderDate", DateType()),
    StructField ("CustomerName", StringType()),
    StructField ("Email", StringType()),
    StructField ("Item", StringType()),
     StructField ("Quantity", IntegerType()),
    StructField ("UnitPricer", FloatType()),
    StructField ("Tax", FloatType())
])
df = spark.read.format("csv").schema(headerschema).load("Files/orders/*.csv")
display(df.limit(25))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

filtereddf = df["CustomerName","Email"]
print(filtereddf.count())
print(filtereddf.distinct().count())
display(filtereddf)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

filtereddf = df["CustomerName","Email"].where(df["Item"]=="Mountain-200 Silver, 38")
print(filtereddf.count())
print(filtereddf.distinct().count())
display(filtereddf)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

productpurchased = df["Item","Quantity"].groupBy("Item").sum()
display(productpurchased)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import *

# Create Year and Month columns
transformed_df = df.withColumn("Year", year(col("OrderDate"))).withColumn("Month", month(col("OrderDate")))

# Create the new FirstName and LastName fields
transformed_df = transformed_df.withColumn("FirstName", split(col("CustomerName"), " ").getItem(0)).withColumn("LastName", split(col("CustomerName"), " ").getItem(1))

# Filter and reorder columns
transformed_df = transformed_df["SalesOrderNumber", "SalesOrderLineNumber", "OrderDate", "Year", "Month", "FirstName", "LastName", "Email", "Item", "Quantity", "UnitPricer", "Tax"]

# Display the first five orders
display(transformed_df.limit(15))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

transformed_df.write.mode("overwrite").parquet("Files/TransformedData/orders")
print("Transformed data loaded into lakehouse")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

ordersdf = spark.read.format("parquet").load("Files/TransformedData/orders")
display(ordersdf)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

ordersdf.write.partitionBy("year","Month").mode("overwrite").parquet("Files/PrtitionedData")
print("Partioned Data loaded")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.write.format("delta").saveAsTable("SalesOrders")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql("select * FROM lake28nov.dbo.SalesOrders")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * from dbo.SalesOrders

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT YEAR(OrderDate) as OrderYear,
# MAGIC Sum((UnitPricer * Quantity) + Tax) as GrossRevenue
# MAGIC FROM SalesOrders
# MAGIC GROUP By YEAR(OrderDate)
# MAGIC ORDER by orderYear;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

sqlQuery = "SELECT CAST(YEAR(OrderDate) AS CHAR(4)) AS OrderYear, \
               SUM((UnitPricer * Quantity) + Tax) AS GrossRevenue, \
               COUNT(DISTINCT SalesOrderNumber) AS YearlyCounts \
           FROM salesorders \
           GROUP BY CAST(YEAR(OrderDate) AS CHAR(4)) \
           ORDER BY OrderYear"
df_spark = spark.sql(sqlQuery)
df_spark.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from matplotlib import pyplot as plt

# matplotlib requires a Pandas dataframe, not a Spark one
df_sales = df_spark.toPandas()

# Create a bar plot of revenue by year
plt.bar(x=df_sales['OrderYear'], height=df_sales['GrossRevenue'])

# Display the plot
plt.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from matplotlib import pyplot as plt

# Clear the plot area
plt.clf()

# Create a bar plot of revenue by year
plt.bar(x=df_sales['OrderYear'], height=df_sales['GrossRevenue'], color='orange')

# Customize the chart
plt.title('Revenue by Year')
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.grid(color='#95a5a6', linestyle='--', linewidth=2, axis='y', alpha=0.7)
plt.xticks(rotation=45)

# Show the figure
plt.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from matplotlib import pyplot as plt

# Clear the plot area
plt.clf()

# Create a Figure
fig = plt.figure(figsize=(8,3))

# Create a bar plot of revenue by year
plt.bar(x=df_sales['OrderYear'], height=df_sales['GrossRevenue'], color='orange')

# Customize the chart
plt.title('Revenue by Year')
plt.xlabel('Year')
plt.ylabel('Revenue')
plt.grid(color='#95a5a6', linestyle='--', linewidth=2, axis='y', alpha=0.7)
plt.xticks(rotation=45)

# Show the figure
plt.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
