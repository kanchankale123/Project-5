CREATE TABLE [dbo].[Product] (
    [ProdID]   INT          NOT NULL,
    [ProdName] VARCHAR (50) NOT NULL
);


GO

ALTER TABLE [dbo].[Product]
    ADD PRIMARY KEY NONCLUSTERED ([ProdID] ASC) NOT ENFORCED;


GO