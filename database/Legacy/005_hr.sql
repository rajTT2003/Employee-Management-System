

-- =======================================================
-- 6. HR SCHEMA
-- Human resource management
-- =======================================================

-- -------------------------------------------------------
-- Departments
-- -------------------------------------------------------

IF OBJECT_ID('hr.Departments', 'U') IS NULL
BEGIN
    CREATE TABLE hr.Departments
    (
        DepartmentId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        DepartmentName NVARCHAR(100) NOT NULL,

        CONSTRAINT PK_Departments
            PRIMARY KEY (DepartmentId),

        CONSTRAINT FK_Departments_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_Departments_Company_Name
            UNIQUE (CompanyId, DepartmentName)
    );
END;
GO

-- -------------------------------------------------------
-- Positions
-- -------------------------------------------------------

IF OBJECT_ID('hr.Positions', 'U') IS NULL
BEGIN
    CREATE TABLE hr.Positions
    (
        PositionId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        PositionName NVARCHAR(100) NOT NULL,

        CONSTRAINT PK_Positions
            PRIMARY KEY (PositionId),

        CONSTRAINT FK_Positions_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_Positions_Company_Name
            UNIQUE (CompanyId, PositionName)
    );
END;
GO

-- -------------------------------------------------------
-- Employees
-- -------------------------------------------------------

IF OBJECT_ID('hr.Employees', 'U') IS NULL
BEGIN
    CREATE TABLE hr.Employees
    (
        EmployeeId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        BranchId INT NULL,
        AddressId INT NULL,

        EmployeeNumber NVARCHAR(50) NOT NULL,
        FirstName NVARCHAR(75) NOT NULL,
        LastName NVARCHAR(75) NOT NULL,
        Email NVARCHAR(150) NULL,

        HireDate DATE NOT NULL,
        TerminationDate DATE NULL,

        EmploymentStatus NVARCHAR(30) NOT NULL
            DEFAULT 'ACTIVE',

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Employees_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        UpdatedAt DATETIME2(0) NULL,

        CONSTRAINT PK_Employees
            PRIMARY KEY (EmployeeId),

        CONSTRAINT FK_Employees_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT FK_Employees_Branches
            FOREIGN KEY (BranchId)
            REFERENCES core.Branches(BranchId),

        CONSTRAINT FK_Employees_Addresses
            FOREIGN KEY (AddressId)
            REFERENCES core.Addresses(AddressId),

        CONSTRAINT UQ_Employees_Company_Number
            UNIQUE (CompanyId, EmployeeNumber),

        CONSTRAINT CK_Employees_Status
            CHECK (EmploymentStatus IN
                ('ACTIVE', 'INACTIVE', 'ON_LEAVE', 'TERMINATED')),

        CONSTRAINT CK_Employees_EmploymentDates
            CHECK (TerminationDate IS NULL OR TerminationDate >= HireDate)
    );
END;
GO

-- -------------------------------------------------------
-- Employee Assignments
-- -------------------------------------------------------

IF OBJECT_ID('hr.EmployeeAssignments', 'U') IS NULL
BEGIN
    CREATE TABLE hr.EmployeeAssignments
    (
        AssignmentId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        BranchId INT NOT NULL,
        DepartmentId INT NULL,
        PositionId INT NULL,

        EffectiveFrom DATE NOT NULL,
        EffectiveTo DATE NULL,
        IsPrimary BIT NOT NULL DEFAULT 1,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_EmployeeAssignments_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_EmployeeAssignments
            PRIMARY KEY (AssignmentId),

        CONSTRAINT FK_EmployeeAssignments_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeAssignments_Branches
            FOREIGN KEY (BranchId)
            REFERENCES core.Branches(BranchId),

        CONSTRAINT FK_EmployeeAssignments_Departments
            FOREIGN KEY (DepartmentId)
            REFERENCES hr.Departments(DepartmentId),

        CONSTRAINT FK_EmployeeAssignments_Positions
            FOREIGN KEY (PositionId)
            REFERENCES hr.Positions(PositionId),

        CONSTRAINT CK_EmployeeAssignments_Dates
            CHECK (EffectiveTo IS NULL OR EffectiveTo >= EffectiveFrom)
    );
END;
GO

-- -------------------------------------------------------
-- Employee Compensations
-- -------------------------------------------------------

IF OBJECT_ID('hr.EmployeeCompensations', 'U') IS NULL
BEGIN
    CREATE TABLE hr.EmployeeCompensations
    (
        CompensationId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,

        PayType NVARCHAR(30) NOT NULL,
        BaseRate DECIMAL(19,4) NOT NULL,
        PayFrequencyId INT NOT NULL,
        CurrencyCode CHAR(3) NOT NULL DEFAULT 'JMD',

        EffectiveFrom DATE NOT NULL,
        EffectiveTo DATE NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_EmployeeCompensations_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_EmployeeCompensations
            PRIMARY KEY (CompensationId),

        CONSTRAINT FK_EmployeeCompensations_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeCompensations_PayFrequencies
            FOREIGN KEY (PayFrequencyId)
            REFERENCES config.PayFrequencies(PayFrequencyId),

        CONSTRAINT CK_EmployeeCompensations_PayType
            CHECK (PayType IN ('SALARY', 'HOURLY', 'DAILY', 'CONTRACT')),

        CONSTRAINT CK_EmployeeCompensations_BaseRate
            CHECK (BaseRate >= 0),

        CONSTRAINT CK_EmployeeCompensations_Dates
            CHECK (EffectiveTo IS NULL OR EffectiveTo >= EffectiveFrom)
    );
END;
GO

-- -------------------------------------------------------
-- Employee Allowances
-- -------------------------------------------------------

IF OBJECT_ID('hr.EmployeeAllowances', 'U') IS NULL
BEGIN
    CREATE TABLE hr.EmployeeAllowances
    (
        EmployeeAllowanceId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        EarningTypeId INT NOT NULL,

        Amount DECIMAL(19,4) NOT NULL,
        Frequency NVARCHAR(30) NOT NULL,

        StartDate DATE NOT NULL,
        EndDate DATE NULL,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_EmployeeAllowances
            PRIMARY KEY (EmployeeAllowanceId),

        CONSTRAINT FK_EmployeeAllowances_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeAllowances_EarningTypes
            FOREIGN KEY (EarningTypeId)
            REFERENCES config.EarningTypes(EarningTypeId),

        CONSTRAINT CK_EmployeeAllowances_Amount
            CHECK (Amount >= 0),

        CONSTRAINT CK_EmployeeAllowances_Dates
            CHECK (EndDate IS NULL OR EndDate >= StartDate)
    );
END;
GO

-- -------------------------------------------------------
-- Employee Deductions
-- -------------------------------------------------------

IF OBJECT_ID('hr.EmployeeDeductions', 'U') IS NULL
BEGIN
    CREATE TABLE hr.EmployeeDeductions
    (
        EmployeeDeductionId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        DeductionTypeId INT NOT NULL,

        AmountOrRate DECIMAL(19,4) NOT NULL,
        Frequency NVARCHAR(30) NOT NULL,

        StartDate DATE NOT NULL,
        EndDate DATE NULL,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_EmployeeDeductions
            PRIMARY KEY (EmployeeDeductionId),

        CONSTRAINT FK_EmployeeDeductions_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeDeductions_DeductionTypes
            FOREIGN KEY (DeductionTypeId)
            REFERENCES config.DeductionTypes(DeductionTypeId),

        CONSTRAINT CK_EmployeeDeductions_Amount
            CHECK (AmountOrRate >= 0),

        CONSTRAINT CK_EmployeeDeductions_Dates
            CHECK (EndDate IS NULL OR EndDate >= StartDate)
    );
END;
GO

-- -------------------------------------------------------
-- Employee Documents
-- -------------------------------------------------------

IF OBJECT_ID('hr.EmployeeDocuments', 'U') IS NULL
BEGIN
    CREATE TABLE hr.EmployeeDocuments
    (
        DocumentId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,

        DocumentType NVARCHAR(75) NOT NULL,
        FileReference NVARCHAR(500) NOT NULL,

        UploadedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_EmployeeDocuments_UploadedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_EmployeeDocuments
            PRIMARY KEY (DocumentId),

        CONSTRAINT FK_EmployeeDocuments_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId)
    );
END;
GO
