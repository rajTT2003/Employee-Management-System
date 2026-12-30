
-- =======================================================
-- 3. CORE SCHEMA
-- Organization and shared information
-- =======================================================

-- -------------------------------------------------------
-- Countries
-- -------------------------------------------------------

IF OBJECT_ID('core.Countries', 'U') IS NULL
BEGIN
    CREATE TABLE core.Countries
    (
        CountryCode CHAR(2) NOT NULL,
        CountryName NVARCHAR(100) NOT NULL,
        CurrencyCode CHAR(3) NOT NULL,

        CONSTRAINT PK_Countries
            PRIMARY KEY (CountryCode),

        CONSTRAINT UQ_Countries_CountryName
            UNIQUE (CountryName)
    );
END;
GO

-- -------------------------------------------------------
-- Addresses
-- -------------------------------------------------------

IF OBJECT_ID('core.Addresses', 'U') IS NULL
BEGIN
    CREATE TABLE core.Addresses
    (
        AddressId INT IDENTITY(1,1) NOT NULL,
        CountryCode CHAR(2) NOT NULL,
        StreetAddress NVARCHAR(200) NOT NULL,
        City NVARCHAR(100) NULL,
        Parish NVARCHAR(100) NULL,
        PostalCode NVARCHAR(20) NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Addresses_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_Addresses
            PRIMARY KEY (AddressId),

        CONSTRAINT FK_Addresses_Countries
            FOREIGN KEY (CountryCode)
            REFERENCES core.Countries(CountryCode)
    );
END;
GO

-- -------------------------------------------------------
-- Companies
-- -------------------------------------------------------

IF OBJECT_ID('core.Companies', 'U') IS NULL
BEGIN
    CREATE TABLE core.Companies
    (
        CompanyId INT IDENTITY(1,1) NOT NULL,
        CompanyName NVARCHAR(150) NOT NULL,
        RegistrationNumber NVARCHAR(100) NULL,
        CurrencyCode CHAR(3) NOT NULL DEFAULT 'JMD',

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Companies_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        UpdatedAt DATETIME2(0) NULL,

        CONSTRAINT PK_Companies
            PRIMARY KEY (CompanyId)
    );
END;
GO

-- -------------------------------------------------------
-- Branches
-- -------------------------------------------------------

IF OBJECT_ID('core.Branches', 'U') IS NULL
BEGIN
    CREATE TABLE core.Branches
    (
        BranchId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        AddressId INT NULL,
        BranchName NVARCHAR(150) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Branches_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_Branches
            PRIMARY KEY (BranchId),

        CONSTRAINT FK_Branches_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT FK_Branches_Addresses
            FOREIGN KEY (AddressId)
            REFERENCES core.Addresses(AddressId),

        CONSTRAINT UQ_Branches_Company_BranchName
            UNIQUE (CompanyId, BranchName)
    );
END;
GO

