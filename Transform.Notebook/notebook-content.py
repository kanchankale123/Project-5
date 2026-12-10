# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "4657e139-7915-44a6-88c7-244cda876fd6",
# META       "default_lakehouse_name": "LakeStore7dec",
# META       "default_lakehouse_workspace_id": "9afe357a-f24d-4bba-9076-edb5f21b6fe4",
# META       "known_lakehouses": [
# META         {
# META           "id": "4657e139-7915-44a6-88c7-244cda876fd6"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # Welcome to your new notebook
# # Let's Transform ingested data


# PARAMETERS CELL ********************

table_name = "Newsales"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/IngestedData/sales.csv")
# df now is a Spark DataFrame containing CSV data from "Files/IngestedData/sales.csv".
display(df)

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
transformed_df = transformed_df["SalesOrderNumber", "SalesOrderLineNumber", "OrderDate", "Year", "Month", "FirstName", "LastName", "EmailAddress", "Item", "Quantity", "UnitPrice", "TaxAmount"]

# Display the first five orders
display(transformed_df.limit(15))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

transformed_df.write.format("delta").saveAsTable(table_name)
print("Transformed data loaded into table")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC UPDATE dbo.Newsales
# MAGIC set UnitPrice = UnitPrice * 2
# MAGIC where Item = "Mountain-100 Silver, 44"

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
