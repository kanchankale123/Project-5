CREATE TABLE [dbo].[CloneofProduct] (
    [ProdID]   INT          NOT NULL,
    [ProdName] VARCHAR (50) NOT NULL
);


GO

ALTER TABLE [dbo].[CloneofProduct]
    ADD PRIMARY KEY NONCLUSTERED ([ProdID] ASC) NOT ENFORCED;


GO