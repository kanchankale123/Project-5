[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "orders_DataDestination", IsNewTarget = true], Settings = [Kind = "Manual", AllowCreation = true, ColumnSettings = [Mappings = {[SourceColumnName = "SalesOrderID", DestinationColumnName = "SalesOrderID"], [SourceColumnName = "OrderDate", DestinationColumnName = "OrderDate"], [SourceColumnName = "CustomerID", DestinationColumnName = "CustomerID"], [SourceColumnName = "LineItem", DestinationColumnName = "LineItem"], [SourceColumnName = "ProductID", DestinationColumnName = "ProductID"], [SourceColumnName = "OrderQty", DestinationColumnName = "OrderQty"], [SourceColumnName = "ItemTotal", DestinationColumnName = "ItemTotal"], [SourceColumnName = "Year", DestinationColumnName = "Year"]}], DynamicSchema = true, UpdateMethod = [Kind = "Replace"], TypeSettings = [Kind = "Table"]]]}]
shared orders = let
  Source = Csv.Document(Web.Contents("https://raw.githubusercontent.com/MicrosoftLearning/dp-data/main/orders.csv"), [Delimiter = ",", Columns = 7, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"SalesOrderID", Int64.Type}, {"OrderDate", type date}, {"CustomerID", Int64.Type}, {"LineItem", Int64.Type}, {"ProductID", Int64.Type}, {"OrderQty", Int64.Type}, {"LineItemTotal", type number}}),
  #"Added custom" = Table.TransformColumnTypes(Table.AddColumn(#"Changed column type", "Year", each Date.Year([OrderDate])), {{"Year", Int64.Type}}),
  #"Sorted rows" = Table.Sort(#"Added custom", {{"SalesOrderID", Order.Ascending}}),
  #"Filtered rows" = Table.SelectRows(#"Sorted rows", each ([OrderQty] <> 1 and [OrderQty] <> 2 and [OrderQty] <> 3 and [OrderQty] <> 4)),
  #"Renamed columns" = Table.RenameColumns(#"Filtered rows", {{"LineItemTotal", "ItemTotal"}})
in
  #"Renamed columns";
shared orders_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "9afe357a-f24d-4bba-9076-edb5f21b6fe4"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "4657e139-7915-44a6-88c7-244cda876fd6"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "orders8dec", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
