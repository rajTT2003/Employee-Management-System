

-- =======================================================
-- 4. CONFIG SCHEMA
-- Payroll rules and system configuration
-- =======================================================

-- -------------------------------------------------------
-- Earning Types
-- -------------------------------------------------------

IF OBJECT_ID('config.EarningTypes', 'U') IS NULL
BEGIN
    CREATE TABLE config.EarningTypes
    (
        EarningTypeId INT IDENTITY(1,1) NOT NULL,
        EarningName NVARCHAR(100) NOT NULL,
        RateMultiplier DECIMAL(9,4) NOT NULL DEFAULT 1.0000,
        IsTaxable BIT NOT NULL DEFAULT 1,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_EarningTypes
            PRIMARY KEY (EarningTypeId),

        CONSTRAINT UQ_EarningTypes_EarningName
            UNIQUE (EarningName),

        CONSTRAINT CK_EarningTypes_RateMultiplier
            CHECK (RateMultiplier >= 0)
    );
END;
GO

-- -------------------------------------------------------
-- Deduction Types
-- -------------------------------------------------------

IF OBJECT_ID('config.DeductionTypes', 'U') IS NULL
BEGIN
    CREATE TABLE config.DeductionTypes
    (
        DeductionTypeId INT IDENTITY(1,1) NOT NULL,
        DeductionName NVARCHAR(100) NOT NULL,
        CalculationType NVARCHAR(30) NOT NULL,
        IsPreTax BIT NOT NULL DEFAULT 0,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_DeductionTypes
            PRIMARY KEY (DeductionTypeId),

        CONSTRAINT UQ_DeductionTypes_DeductionName
            UNIQUE (DeductionName),

        CONSTRAINT CK_DeductionTypes_CalculationType
            CHECK (CalculationType IN
                ('FIXED', 'PERCENTAGE', 'FORMULA'))
    );
END;
GO

-- -------------------------------------------------------
-- Tax Rules
-- -------------------------------------------------------

IF OBJECT_ID('config.TaxRules', 'U') IS NULL
BEGIN
    CREATE TABLE config.TaxRules
    (
        TaxRuleId INT IDENTITY(1,1) NOT NULL,
        CountryCode CHAR(2) NOT NULL,
        TaxName NVARCHAR(100) NOT NULL,
        TaxType NVARCHAR(30) NOT NULL,
        EffectiveFrom DATE NOT NULL,
        EffectiveTo DATE NULL,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_TaxRules
            PRIMARY KEY (TaxRuleId),

        CONSTRAINT FK_TaxRules_Countries
            FOREIGN KEY (CountryCode)
            REFERENCES core.Countries(CountryCode),

        CONSTRAINT CK_TaxRules_EffectiveDates
            CHECK (EffectiveTo IS NULL OR EffectiveTo >= EffectiveFrom)
    );
END;
GO

-- -------------------------------------------------------
-- Tax Brackets
-- -------------------------------------------------------

IF OBJECT_ID('config.TaxBrackets', 'U') IS NULL
BEGIN
    CREATE TABLE config.TaxBrackets
    (
        TaxBracketId INT IDENTITY(1,1) NOT NULL,
        TaxRuleId INT NOT NULL,
        LowerLimit DECIMAL(19,4) NOT NULL,
        UpperLimit DECIMAL(19,4) NULL,
        RatePercent DECIMAL(9,4) NOT NULL,

        CONSTRAINT PK_TaxBrackets
            PRIMARY KEY (TaxBracketId),

        CONSTRAINT FK_TaxBrackets_TaxRules
            FOREIGN KEY (TaxRuleId)
            REFERENCES config.TaxRules(TaxRuleId),

        CONSTRAINT CK_TaxBrackets_LowerLimit
            CHECK (LowerLimit >= 0),

        CONSTRAINT CK_TaxBrackets_UpperLimit
            CHECK (UpperLimit IS NULL OR UpperLimit > LowerLimit),

        CONSTRAINT CK_TaxBrackets_RatePercent
            CHECK (RatePercent BETWEEN 0 AND 100)
    );
END;
GO

-- -------------------------------------------------------
-- Tax Rule Components
-- -------------------------------------------------------

IF OBJECT_ID('config.TaxRuleComponents', 'U') IS NULL
BEGIN
    CREATE TABLE config.TaxRuleComponents
    (
        ComponentId INT IDENTITY(1,1) NOT NULL,
        TaxRuleId INT NOT NULL,
        ComponentName NVARCHAR(100) NOT NULL,
        CalculationType NVARCHAR(30) NOT NULL,
        CalculationBasis NVARCHAR(50) NOT NULL,
        RatePercent DECIMAL(9,4) NULL,
        AnnualThreshold DECIMAL(19,4) NULL,
        AnnualCap DECIMAL(19,4) NULL,

        CONSTRAINT PK_TaxRuleComponents
            PRIMARY KEY (ComponentId),

        CONSTRAINT FK_TaxRuleComponents_TaxRules
            FOREIGN KEY (TaxRuleId)
            REFERENCES config.TaxRules(TaxRuleId),

        CONSTRAINT CK_TaxRuleComponents_CalculationType
            CHECK (CalculationType IN
                ('FIXED', 'PERCENTAGE', 'BRACKET', 'FORMULA')),

        CONSTRAINT CK_TaxRuleComponents_Rate
            CHECK (RatePercent IS NULL OR RatePercent BETWEEN 0 AND 100),

        CONSTRAINT CK_TaxRuleComponents_Threshold
            CHECK (AnnualThreshold IS NULL OR AnnualThreshold >= 0),

        CONSTRAINT CK_TaxRuleComponents_Cap
            CHECK (AnnualCap IS NULL OR AnnualCap >= 0)
    );
END;
GO

-- -------------------------------------------------------
-- Pay Frequencies
-- -------------------------------------------------------

IF OBJECT_ID('config.PayFrequencies', 'U') IS NULL
BEGIN
    CREATE TABLE config.PayFrequencies
    (
        PayFrequencyId INT IDENTITY(1,1) NOT NULL,
        FrequencyName NVARCHAR(50) NOT NULL,
        PeriodsPerYear INT NOT NULL,

        CONSTRAINT PK_PayFrequencies
            PRIMARY KEY (PayFrequencyId),

        CONSTRAINT UQ_PayFrequencies_Name
            UNIQUE (FrequencyName),

        CONSTRAINT CK_PayFrequencies_Periods
            CHECK (PeriodsPerYear > 0)
    );
END;
GO

-- -------------------------------------------------------
-- Payroll Settings
-- -------------------------------------------------------

IF OBJECT_ID('config.PayrollSettings', 'U') IS NULL
BEGIN
    CREATE TABLE config.PayrollSettings
    (
        PayrollSettingId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        SettingName NVARCHAR(100) NOT NULL,
        SettingValue NVARCHAR(MAX) NULL,

        UpdatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_PayrollSettings_UpdatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_PayrollSettings
            PRIMARY KEY (PayrollSettingId),

        CONSTRAINT FK_PayrollSettings_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_PayrollSettings_Company_Setting
            UNIQUE (CompanyId, SettingName)
    );
END;
GO

-- -------------------------------------------------------
-- System Settings
-- -------------------------------------------------------

IF OBJECT_ID('config.SystemSettings', 'U') IS NULL
BEGIN
    CREATE TABLE config.SystemSettings
    (
        SystemSettingId INT IDENTITY(1,1) NOT NULL,
        SettingName NVARCHAR(100) NOT NULL,
        SettingValue NVARCHAR(MAX) NULL,

        UpdatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_SystemSettings_UpdatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_SystemSettings
            PRIMARY KEY (SystemSettingId),

        CONSTRAINT UQ_SystemSettings_Name
            UNIQUE (SettingName)
    );
END;
GO

