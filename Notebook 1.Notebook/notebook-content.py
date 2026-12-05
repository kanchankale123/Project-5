# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "d0c95dd0-20a9-4a80-b35f-b643140a1546",
# META       "default_lakehouse_name": "samplelake28nov",
# META       "default_lakehouse_workspace_id": "6e01d53b-9800-49f7-ab53-b919a265cd00",
# META       "known_lakehouses": [
# META         {
# META           "id": "d0c95dd0-20a9-4a80-b35f-b643140a1546"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # Sales Analysis Demo

# CELL ********************

sales = [
    {"region":"India","amount":1000},
    {"region":"US","amount":2000},
    {"region":"Europe","amount":1500}
]

total = sum(x["amount"] for x in sales)

print(f"Total Sales = {total}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
