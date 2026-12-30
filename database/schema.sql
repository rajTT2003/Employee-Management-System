-- EMPLOYEE MANAGEMENT SYSTEM
-- Database: EmployeeManagementDB
-- DBMS: Microsoft SQL Server
-- Version: Initial Database Schema

-- 1. DATABASE CREATION

IF DB_ID('EmployeeManagementDB') IS NULL
BEGIN
    CREATE DATABASE EmployeeManagementDB;
END;
GO

USE EmployeeManagementDB;
GO

-- 2. SCHEMA CREATION

IF SCHEMA_ID('core') IS NULL
    EXEC('CREATE SCHEMA core');
GO

IF SCHEMA_ID('hr') IS NULL
    EXEC('CREATE SCHEMA hr');
GO

IF SCHEMA_ID('attendance') IS NULL
    EXEC('CREATE SCHEMA attendance');
GO

IF SCHEMA_ID('payroll') IS NULL
    EXEC('CREATE SCHEMA payroll');
GO

IF SCHEMA_ID('config') IS NULL
    EXEC('CREATE SCHEMA config');
GO

IF SCHEMA_ID('security') IS NULL
    EXEC('CREATE SCHEMA security');
GO

-- 3. CORE SCHEMA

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

-- 4. CONFIG SCHEMA

IF OBJECT_ID('config.EarningTypes', 'U') IS NULL
BEGIN
    CREATE TABLE config.EarningTypes
    (
        EarningTypeId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        EarningName NVARCHAR(100) NOT NULL,
        RateMultiplier DECIMAL(9,4) NOT NULL DEFAULT 1.0000,
        IsTaxable BIT NOT NULL DEFAULT 1,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_EarningTypes
            PRIMARY KEY (EarningTypeId),

        CONSTRAINT FK_EarningTypes_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_EarningTypes_Company_EarningName
            UNIQUE (CompanyId, EarningName),

        CONSTRAINT CK_EarningTypes_RateMultiplier
            CHECK (RateMultiplier >= 0)
    );
END;
GO

IF OBJECT_ID('config.DeductionTypes', 'U') IS NULL
BEGIN
    CREATE TABLE config.DeductionTypes
    (
        DeductionTypeId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        DeductionName NVARCHAR(100) NOT NULL,
        CalculationType NVARCHAR(30) NOT NULL,
        IsPreTax BIT NOT NULL DEFAULT 0,
        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_DeductionTypes
            PRIMARY KEY (DeductionTypeId),

        CONSTRAINT FK_DeductionTypes_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_DeductionTypes_Company_DeductionName
            UNIQUE (CompanyId, DeductionName),

        CONSTRAINT CK_DeductionTypes_CalculationType
            CHECK (CalculationType IN
                ('FIXED', 'PERCENTAGE', 'FORMULA'))
    );
END;
GO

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

-- 5. SECURITY SCHEMA

IF OBJECT_ID('security.Users', 'U') IS NULL
BEGIN
    CREATE TABLE security.Users
    (
        UserId INT IDENTITY(1,1) NOT NULL,
        Email NVARCHAR(150) NOT NULL,
        PasswordHash NVARCHAR(500) NOT NULL,
        IsActive BIT NOT NULL DEFAULT 1,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Users_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_Users
            PRIMARY KEY (UserId),

        CONSTRAINT UQ_Users_Email
            UNIQUE (Email)
    );
END;
GO

IF OBJECT_ID('security.Roles', 'U') IS NULL
BEGIN
    CREATE TABLE security.Roles
    (
        RoleId INT IDENTITY(1,1) NOT NULL,
        RoleName NVARCHAR(50) NOT NULL,
        Description NVARCHAR(250) NULL,

        CONSTRAINT PK_Roles
            PRIMARY KEY (RoleId),

        CONSTRAINT UQ_Roles_RoleName
            UNIQUE (RoleName)
    );
END;
GO

IF OBJECT_ID('security.Permissions', 'U') IS NULL
BEGIN
    CREATE TABLE security.Permissions
    (
        PermissionId INT IDENTITY(1,1) NOT NULL,
        PermissionName NVARCHAR(100) NOT NULL,
        Description NVARCHAR(250) NULL,

        CONSTRAINT PK_Permissions
            PRIMARY KEY (PermissionId),

        CONSTRAINT UQ_Permissions_Name
            UNIQUE (PermissionName)
    );
END;
GO

IF OBJECT_ID('security.UserRoles', 'U') IS NULL
BEGIN
    CREATE TABLE security.UserRoles
    (
        UserRoleId INT IDENTITY(1,1) NOT NULL,
        UserId INT NOT NULL,
        RoleId INT NOT NULL,

        CONSTRAINT PK_UserRoles
            PRIMARY KEY (UserRoleId),

        CONSTRAINT FK_UserRoles_Users
            FOREIGN KEY (UserId)
            REFERENCES security.Users(UserId),

        CONSTRAINT FK_UserRoles_Roles
            FOREIGN KEY (RoleId)
            REFERENCES security.Roles(RoleId),

        CONSTRAINT UQ_UserRoles_User_Role
            UNIQUE (UserId, RoleId)
    );
END;
GO

IF OBJECT_ID('security.RolePermissions', 'U') IS NULL
BEGIN
    CREATE TABLE security.RolePermissions
    (
        RolePermissionId INT IDENTITY(1,1) NOT NULL,
        RoleId INT NOT NULL,
        PermissionId INT NOT NULL,

        CONSTRAINT PK_RolePermissions
            PRIMARY KEY (RolePermissionId),

        CONSTRAINT FK_RolePermissions_Roles
            FOREIGN KEY (RoleId)
            REFERENCES security.Roles(RoleId),

        CONSTRAINT FK_RolePermissions_Permissions
            FOREIGN KEY (PermissionId)
            REFERENCES security.Permissions(PermissionId),

        CONSTRAINT UQ_RolePermissions_Role_Permission
            UNIQUE (RoleId, PermissionId)
    );
END;
GO

IF OBJECT_ID('security.RefreshTokens', 'U') IS NULL
BEGIN
    CREATE TABLE security.RefreshTokens
    (
        RefreshTokenId INT IDENTITY(1,1) NOT NULL,
        UserId INT NOT NULL,
        TokenHash NVARCHAR(500) NOT NULL,
        ExpiresAt DATETIME2(0) NOT NULL,
        RevokedAt DATETIME2(0) NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_RefreshTokens_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_RefreshTokens
            PRIMARY KEY (RefreshTokenId),

        CONSTRAINT FK_RefreshTokens_Users
            FOREIGN KEY (UserId)
            REFERENCES security.Users(UserId),

        CONSTRAINT UQ_RefreshTokens_TokenHash
            UNIQUE (TokenHash),

        CONSTRAINT CK_RefreshTokens_Expiry
            CHECK (ExpiresAt > CreatedAt)
    );
END;
GO

-- 6. HR SCHEMA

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

-- Company Users

IF OBJECT_ID('security.CompanyUsers', 'U') IS NULL
BEGIN
    CREATE TABLE security.CompanyUsers
    (
        CompanyUserId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        UserId INT NOT NULL,
        EmployeeId INT NULL,

        IsActive BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_CompanyUsers
            PRIMARY KEY (CompanyUserId),

        CONSTRAINT FK_CompanyUsers_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT FK_CompanyUsers_Users
            FOREIGN KEY (UserId)
            REFERENCES security.Users(UserId),

        CONSTRAINT FK_CompanyUsers_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT UQ_CompanyUsers_Company_User
            UNIQUE (CompanyId, UserId),

        CONSTRAINT UQ_CompanyUsers_Employee
            UNIQUE (CompanyId, EmployeeId)
    );
END;
GO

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

-- 7. ATTENDANCE SCHEMA

IF OBJECT_ID('attendance.AttendanceRecords', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.AttendanceRecords
    (
        AttendanceId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        AttendanceDate DATE NOT NULL,

        AttendanceStatus NVARCHAR(30) NOT NULL,
        ClockIn DATETIME2(0) NULL,
        ClockOut DATETIME2(0) NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_AttendanceRecords_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_AttendanceRecords
            PRIMARY KEY (AttendanceId),

        CONSTRAINT FK_AttendanceRecords_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT UQ_AttendanceRecords_Employee_Date
            UNIQUE (EmployeeId, AttendanceDate),

        CONSTRAINT CK_AttendanceRecords_Status
            CHECK (AttendanceStatus IN
                ('PRESENT', 'ABSENT', 'LATE', 'HALF_DAY', 'HOLIDAY', 'ON_LEAVE')),

        CONSTRAINT CK_AttendanceRecords_ClockTimes
            CHECK (ClockOut IS NULL OR ClockIn IS NULL OR ClockOut >= ClockIn)
    );
END;
GO

IF OBJECT_ID('attendance.Timesheets', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.Timesheets
    (
        TimesheetId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        EarningTypeId INT NULL,

        WorkDate DATE NOT NULL,
        ClockIn DATETIME2(0) NULL,
        ClockOut DATETIME2(0) NULL,

        BreakMinutes INT NOT NULL DEFAULT 0,
        HoursWorked DECIMAL(9,4) NOT NULL,

        Status NVARCHAR(30) NOT NULL DEFAULT 'PENDING',

        ApprovedBy INT NULL,
        ApprovedAt DATETIME2(0) NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Timesheets_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_Timesheets
            PRIMARY KEY (TimesheetId),

        CONSTRAINT FK_Timesheets_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_Timesheets_EarningTypes
            FOREIGN KEY (EarningTypeId)
            REFERENCES config.EarningTypes(EarningTypeId),

        CONSTRAINT FK_Timesheets_ApprovedBy
            FOREIGN KEY (ApprovedBy)
            REFERENCES security.Users(UserId),

        CONSTRAINT CK_Timesheets_HoursWorked
            CHECK (HoursWorked >= 0),

        CONSTRAINT CK_Timesheets_BreakMinutes
            CHECK (BreakMinutes >= 0),

        CONSTRAINT CK_Timesheets_Status
            CHECK (Status IN ('PENDING', 'APPROVED', 'REJECTED')),

        CONSTRAINT CK_Timesheets_ClockTimes
            CHECK (ClockOut IS NULL OR ClockIn IS NULL OR ClockOut >= ClockIn)
    );
END;
GO

-- A timesheet may reference the schedule that was expected for that workday.
-- Nullable so historical or exceptional shifts can exist without a schedule.
IF COL_LENGTH('attendance.Timesheets', 'ScheduleId') IS NULL
BEGIN
    ALTER TABLE attendance.Timesheets
    ADD ScheduleId INT NULL;
END;
GO

IF OBJECT_ID('attendance.LeaveTypes', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.LeaveTypes
    (
        LeaveTypeId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,

        LeaveName NVARCHAR(100) NOT NULL,
        IsPaid BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_LeaveTypes
            PRIMARY KEY (LeaveTypeId),

        CONSTRAINT FK_LeaveTypes_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_LeaveTypes_Company_Name
            UNIQUE (CompanyId, LeaveName)
    );
END;
GO

IF OBJECT_ID('attendance.EmployeeLeaves', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.EmployeeLeaves
    (
        EmployeeLeaveId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        LeaveTypeId INT NOT NULL,

        StartDate DATE NOT NULL,
        EndDate DATE NOT NULL,

        Status NVARCHAR(30) NOT NULL DEFAULT 'PENDING',
        ApprovedBy INT NULL,
        ApprovedAt DATETIME2(0) NULL,

        Reason NVARCHAR(500) NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_EmployeeLeaves_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_EmployeeLeaves
            PRIMARY KEY (EmployeeLeaveId),

        CONSTRAINT FK_EmployeeLeaves_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeLeaves_LeaveTypes
            FOREIGN KEY (LeaveTypeId)
            REFERENCES attendance.LeaveTypes(LeaveTypeId),

        CONSTRAINT FK_EmployeeLeaves_ApprovedBy
            FOREIGN KEY (ApprovedBy)
            REFERENCES security.Users(UserId),

        CONSTRAINT CK_EmployeeLeaves_Dates
            CHECK (EndDate >= StartDate),

        CONSTRAINT CK_EmployeeLeaves_Status
            CHECK (Status IN ('PENDING', 'APPROVED', 'REJECTED', 'CANCELLED'))
    );
END;
GO

IF OBJECT_ID('attendance.PublicHolidays', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.PublicHolidays
    (
        HolidayId INT IDENTITY(1,1) NOT NULL,
        CountryCode CHAR(2) NOT NULL,

        HolidayDate DATE NOT NULL,
        HolidayName NVARCHAR(150) NOT NULL,

        CONSTRAINT PK_PublicHolidays
            PRIMARY KEY (HolidayId),

        CONSTRAINT FK_PublicHolidays_Countries
            FOREIGN KEY (CountryCode)
            REFERENCES core.Countries(CountryCode),

        CONSTRAINT UQ_PublicHolidays_Country_Date
            UNIQUE (CountryCode, HolidayDate)
    );
END;
GO

IF OBJECT_ID('attendance.WorkSchedules', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.WorkSchedules
    (
        ScheduleId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,

        ScheduleName NVARCHAR(100) NOT NULL,
        StartTime TIME NOT NULL,
        EndTime TIME NOT NULL,
        HoursPerDay DECIMAL(9,4) NOT NULL,

        CONSTRAINT PK_WorkSchedules
            PRIMARY KEY (ScheduleId),

        CONSTRAINT FK_WorkSchedules_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_WorkSchedules_Company_Name
            UNIQUE (CompanyId, ScheduleName),

        CONSTRAINT CK_WorkSchedules_Hours
            CHECK (HoursPerDay > 0)
    );
END;
GO

IF NOT EXISTS
(
    SELECT 1
    FROM sys.foreign_keys
    WHERE name = 'FK_Timesheets_WorkSchedules'
      AND parent_object_id = OBJECT_ID('attendance.Timesheets')
)
BEGIN
    ALTER TABLE attendance.Timesheets
    ADD CONSTRAINT FK_Timesheets_WorkSchedules
        FOREIGN KEY (ScheduleId)
        REFERENCES attendance.WorkSchedules(ScheduleId);
END;
GO

-- Work schedule break definitions describe planned breaks for a schedule.
-- They do not prove that an employee actually took the break.
IF OBJECT_ID('attendance.WorkScheduleBreaks', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.WorkScheduleBreaks
    (
        ScheduleBreakId INT IDENTITY(1,1) NOT NULL,
        ScheduleId INT NOT NULL,
        BreakName NVARCHAR(100) NOT NULL,
        BreakStartTime TIME NOT NULL,
        BreakEndTime TIME NOT NULL,
        BreakMinutes AS (DATEDIFF(MINUTE, BreakStartTime, BreakEndTime)) PERSISTED,
        IsPaid BIT NOT NULL DEFAULT 0,

        CONSTRAINT PK_WorkScheduleBreaks
            PRIMARY KEY (ScheduleBreakId),

        CONSTRAINT FK_WorkScheduleBreaks_WorkSchedules
            FOREIGN KEY (ScheduleId)
            REFERENCES attendance.WorkSchedules(ScheduleId),

        CONSTRAINT UQ_WorkScheduleBreaks_Schedule_BreakName
            UNIQUE (ScheduleId, BreakName),

        CONSTRAINT CK_WorkScheduleBreaks_Times
            CHECK (BreakEndTime > BreakStartTime)
    );
END;
GO

-- Effective-dated assignment of a work schedule to an employee.
IF OBJECT_ID('attendance.EmployeeScheduleAssignments', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.EmployeeScheduleAssignments
    (
        EmployeeScheduleAssignmentId INT IDENTITY(1,1) NOT NULL,
        EmployeeId INT NOT NULL,
        ScheduleId INT NOT NULL,
        EffectiveFrom DATE NOT NULL,
        EffectiveTo DATE NULL,

        CONSTRAINT PK_EmployeeScheduleAssignments
            PRIMARY KEY (EmployeeScheduleAssignmentId),

        CONSTRAINT FK_EmployeeScheduleAssignments_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT FK_EmployeeScheduleAssignments_WorkSchedules
            FOREIGN KEY (ScheduleId)
            REFERENCES attendance.WorkSchedules(ScheduleId),

        CONSTRAINT CK_EmployeeScheduleAssignments_Dates
            CHECK (EffectiveTo IS NULL OR EffectiveTo >= EffectiveFrom)
    );
END;
GO

-- Actual break events taken by an employee on a timesheet.
-- ScheduleBreakId is nullable for unscheduled/ad-hoc breaks.
IF OBJECT_ID('attendance.EmployeeBreaks', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.EmployeeBreaks
    (
        BreakId INT IDENTITY(1,1) NOT NULL,
        TimesheetId INT NOT NULL,
        ScheduleBreakId INT NULL,
        BreakStart DATETIME2(0) NOT NULL,
        BreakEnd DATETIME2(0) NULL,
        BreakMinutes AS
        (
            CASE
                WHEN BreakEnd IS NULL THEN NULL
                ELSE DATEDIFF(MINUTE, BreakStart, BreakEnd)
            END
        ) PERSISTED,
        IsPaid BIT NOT NULL DEFAULT 0,

        CONSTRAINT PK_EmployeeBreaks
            PRIMARY KEY (BreakId),

        CONSTRAINT FK_EmployeeBreaks_Timesheets
            FOREIGN KEY (TimesheetId)
            REFERENCES attendance.Timesheets(TimesheetId),

        CONSTRAINT FK_EmployeeBreaks_WorkScheduleBreaks
            FOREIGN KEY (ScheduleBreakId)
            REFERENCES attendance.WorkScheduleBreaks(ScheduleBreakId),

        CONSTRAINT CK_EmployeeBreaks_Dates
            CHECK (BreakEnd IS NULL OR BreakEnd >= BreakStart)
    );
END;
GO

-- Also upgrade an existing EmployeeBreaks table created before ScheduleBreakId existed.
IF COL_LENGTH('attendance.EmployeeBreaks', 'ScheduleBreakId') IS NULL
BEGIN
    ALTER TABLE attendance.EmployeeBreaks
    ADD ScheduleBreakId INT NULL;
END;
GO

IF NOT EXISTS
(
    SELECT 1
    FROM sys.foreign_keys
    WHERE name = 'FK_EmployeeBreaks_WorkScheduleBreaks'
      AND parent_object_id = OBJECT_ID('attendance.EmployeeBreaks')
)
BEGIN
    ALTER TABLE attendance.EmployeeBreaks
    ADD CONSTRAINT FK_EmployeeBreaks_WorkScheduleBreaks
        FOREIGN KEY (ScheduleBreakId)
        REFERENCES attendance.WorkScheduleBreaks(ScheduleBreakId);
END;
GO

-- Company-level break policies determine break entitlement from work duration.
-- Create a new policy version when company rules change; retain old effective dates.
IF OBJECT_ID('attendance.CompanyBreakPolicies', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.CompanyBreakPolicies
    (
        BreakPolicyId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        PolicyName NVARCHAR(100) NOT NULL,
        EffectiveFrom DATE NOT NULL,
        EffectiveTo DATE NULL,
        IsActive BIT NOT NULL DEFAULT 1,
        CreatedAt DATETIME2(0) NOT NULL DEFAULT SYSUTCDATETIME(),
        UpdatedAt DATETIME2(0) NULL,

        CONSTRAINT PK_CompanyBreakPolicies
            PRIMARY KEY (BreakPolicyId),

        CONSTRAINT FK_CompanyBreakPolicies_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT UQ_CompanyBreakPolicies_Company_Name
            UNIQUE (CompanyId, PolicyName),

        CONSTRAINT CK_CompanyBreakPolicies_EffectiveDates
            CHECK (EffectiveTo IS NULL OR EffectiveTo >= EffectiveFrom)
    );
END;
GO

-- Minimum/maximum work-minute ranges are inclusive. NULL maximum means no upper limit.
IF OBJECT_ID('attendance.CompanyBreakPolicyRules', 'U') IS NULL
BEGIN
    CREATE TABLE attendance.CompanyBreakPolicyRules
    (
        BreakPolicyRuleId INT IDENTITY(1,1) NOT NULL,
        BreakPolicyId INT NOT NULL,
        MinimumWorkMinutes INT NOT NULL,
        MaximumWorkMinutes INT NULL,
        BreakMinutes INT NOT NULL,
        IsPaid BIT NOT NULL DEFAULT 0,
        CreatedAt DATETIME2(0) NOT NULL DEFAULT SYSUTCDATETIME(),
        UpdatedAt DATETIME2(0) NULL,

        CONSTRAINT PK_CompanyBreakPolicyRules
            PRIMARY KEY (BreakPolicyRuleId),

        CONSTRAINT FK_CompanyBreakPolicyRules_CompanyBreakPolicies
            FOREIGN KEY (BreakPolicyId)
            REFERENCES attendance.CompanyBreakPolicies(BreakPolicyId),

        CONSTRAINT UQ_CompanyBreakPolicyRules_Policy_Minimum
            UNIQUE (BreakPolicyId, MinimumWorkMinutes),

        CONSTRAINT CK_CompanyBreakPolicyRules_WorkMinutes
            CHECK (MinimumWorkMinutes >= 0 AND
                   (MaximumWorkMinutes IS NULL OR MaximumWorkMinutes >= MinimumWorkMinutes)),

        CONSTRAINT CK_CompanyBreakPolicyRules_BreakMinutes
            CHECK (BreakMinutes > 0)
    );
END;
GO

-- 8. PAYROLL SCHEMA

IF OBJECT_ID('payroll.PayrollPeriods', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayrollPeriods
    (
        PeriodId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        PayFrequencyId INT NOT NULL,

        PeriodStart DATE NOT NULL,
        PeriodEnd DATE NOT NULL,
        PaymentDate DATE NOT NULL,

        Status NVARCHAR(30) NOT NULL DEFAULT 'OPEN',

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_PayrollPeriods_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_PayrollPeriods
            PRIMARY KEY (PeriodId),

        CONSTRAINT FK_PayrollPeriods_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT FK_PayrollPeriods_PayFrequencies
            FOREIGN KEY (PayFrequencyId)
            REFERENCES config.PayFrequencies(PayFrequencyId),

        CONSTRAINT CK_PayrollPeriods_Dates
            CHECK (PeriodEnd >= PeriodStart),

        CONSTRAINT CK_PayrollPeriods_Status
            CHECK (Status IN ('OPEN', 'PROCESSING', 'CLOSED', 'CANCELLED')),

        CONSTRAINT UQ_PayrollPeriods_Company_Start_End
            UNIQUE (CompanyId, PeriodStart, PeriodEnd)
    );
END;
GO

IF OBJECT_ID('payroll.PayrollRuns', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayrollRuns
    (
        PayrollRunId INT IDENTITY(1,1) NOT NULL,
        CompanyId INT NOT NULL,
        PeriodId INT NOT NULL,

        RunNumber INT NOT NULL,
        RunType NVARCHAR(30) NOT NULL DEFAULT 'REGULAR',
        Status NVARCHAR(30) NOT NULL DEFAULT 'PENDING',

        StartedAt DATETIME2(0) NULL,
        CompletedAt DATETIME2(0) NULL,

        ProcessedBy INT NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_PayrollRuns_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_PayrollRuns
            PRIMARY KEY (PayrollRunId),

        CONSTRAINT FK_PayrollRuns_Companies
            FOREIGN KEY (CompanyId)
            REFERENCES core.Companies(CompanyId),

        CONSTRAINT FK_PayrollRuns_Periods
            FOREIGN KEY (PeriodId)
            REFERENCES payroll.PayrollPeriods(PeriodId),

        CONSTRAINT FK_PayrollRuns_ProcessedBy
            FOREIGN KEY (ProcessedBy)
            REFERENCES security.Users(UserId),

        CONSTRAINT UQ_PayrollRuns_Period_RunNumber
            UNIQUE (PeriodId, RunNumber),

        CONSTRAINT CK_PayrollRuns_RunNumber
            CHECK (RunNumber > 0),

        CONSTRAINT CK_PayrollRuns_RunType
            CHECK (RunType IN ('REGULAR', 'SUPPLEMENTARY', 'ADJUSTMENT')),

        CONSTRAINT CK_PayrollRuns_Status
            CHECK (Status IN
                ('PENDING', 'PROCESSING', 'COMPLETED', 'APPROVED',
                 'FINALIZED', 'FAILED', 'CANCELLED'))
    );
END;
GO

IF OBJECT_ID('payroll.Payslips', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.Payslips
    (
        PayslipId INT IDENTITY(1,1) NOT NULL,
        PayrollRunId INT NOT NULL,
        EmployeeId INT NOT NULL,

        CurrencyCode CHAR(3) NOT NULL DEFAULT 'JMD',

        GrossPay DECIMAL(19,4) NOT NULL DEFAULT 0,
        TotalDeductions DECIMAL(19,4) NOT NULL DEFAULT 0,
        NetPay DECIMAL(19,4) NOT NULL DEFAULT 0,
        TaxableIncome DECIMAL(19,4) NOT NULL DEFAULT 0,

        Status NVARCHAR(30) NOT NULL DEFAULT 'DRAFT',

        CalculatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_Payslips_CalculatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_Payslips
            PRIMARY KEY (PayslipId),

        CONSTRAINT FK_Payslips_PayrollRuns
            FOREIGN KEY (PayrollRunId)
            REFERENCES payroll.PayrollRuns(PayrollRunId),

        CONSTRAINT FK_Payslips_Employees
            FOREIGN KEY (EmployeeId)
            REFERENCES hr.Employees(EmployeeId),

        CONSTRAINT UQ_Payslips_Run_Employee
            UNIQUE (PayrollRunId, EmployeeId),

        CONSTRAINT CK_Payslips_Amounts
            CHECK (
                GrossPay >= 0
                AND TotalDeductions >= 0
                AND NetPay >= 0
                AND TaxableIncome >= 0
            ),

        CONSTRAINT CK_Payslips_Status
            CHECK (Status IN
                ('DRAFT', 'PENDING', 'APPROVED', 'FINALIZED', 'VOIDED'))
    );
END;
GO

IF OBJECT_ID('payroll.PayslipEarnings', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipEarnings
    (
        SlipEarningId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,
        EarningTypeId INT NOT NULL,

        Description NVARCHAR(200) NOT NULL,
        Quantity DECIMAL(19,4) NOT NULL DEFAULT 1,
        RateApplied DECIMAL(19,4) NOT NULL DEFAULT 0,
        AmountEarned DECIMAL(19,4) NOT NULL,

        IsTaxable BIT NOT NULL DEFAULT 1,

        CONSTRAINT PK_PayslipEarnings
            PRIMARY KEY (SlipEarningId),

        CONSTRAINT FK_PayslipEarnings_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT FK_PayslipEarnings_EarningTypes
            FOREIGN KEY (EarningTypeId)
            REFERENCES config.EarningTypes(EarningTypeId),

        CONSTRAINT CK_PayslipEarnings_Amounts
            CHECK (Quantity >= 0 AND RateApplied >= 0 AND AmountEarned >= 0)
    );
END;
GO

IF OBJECT_ID('payroll.PayslipDeductions', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipDeductions
    (
        SlipDeductionId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,

        EmployeeDeductionId INT NULL,
        DeductionTypeId INT NOT NULL,

        Description NVARCHAR(200) NOT NULL,
        AmountDeducted DECIMAL(19,4) NOT NULL,

        CONSTRAINT PK_PayslipDeductions
            PRIMARY KEY (SlipDeductionId),

        CONSTRAINT FK_PayslipDeductions_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT FK_PayslipDeductions_EmployeeDeductions
            FOREIGN KEY (EmployeeDeductionId)
            REFERENCES hr.EmployeeDeductions(EmployeeDeductionId),

        CONSTRAINT FK_PayslipDeductions_DeductionTypes
            FOREIGN KEY (DeductionTypeId)
            REFERENCES config.DeductionTypes(DeductionTypeId),

        CONSTRAINT CK_PayslipDeductions_Amount
            CHECK (AmountDeducted >= 0)
    );
END;
GO

IF OBJECT_ID('payroll.PayslipStatutoryDeductions', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipStatutoryDeductions
    (
        StatutoryDeductionId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,
        ComponentId INT NOT NULL,

        Description NVARCHAR(200) NOT NULL,
        TaxableBasis DECIMAL(19,4) NOT NULL DEFAULT 0,
        RateApplied DECIMAL(9,4) NOT NULL DEFAULT 0,
        AmountDeducted DECIMAL(19,4) NOT NULL,

        CONSTRAINT PK_PayslipStatutoryDeductions
            PRIMARY KEY (StatutoryDeductionId),

        CONSTRAINT FK_PayslipStatutoryDeductions_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT FK_PayslipStatutoryDeductions_Components
            FOREIGN KEY (ComponentId)
            REFERENCES config.TaxRuleComponents(ComponentId),

        CONSTRAINT CK_PayslipStatutoryDeductions_Amounts
            CHECK (
                TaxableBasis >= 0
                AND RateApplied >= 0
                AND AmountDeducted >= 0
            )
    );
END;
GO

IF OBJECT_ID('payroll.PayslipPayments', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipPayments
    (
        PaymentId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,

        Amount DECIMAL(19,4) NOT NULL,
        PaymentMethod NVARCHAR(30) NOT NULL,
        PaymentReference NVARCHAR(150) NULL,

        PaymentDate DATE NOT NULL,
        Status NVARCHAR(30) NOT NULL DEFAULT 'PENDING',

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_PayslipPayments_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CONSTRAINT PK_PayslipPayments
            PRIMARY KEY (PaymentId),

        CONSTRAINT FK_PayslipPayments_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT CK_PayslipPayments_Amount
            CHECK (Amount > 0),

        CONSTRAINT CK_PayslipPayments_Status
            CHECK (Status IN
                ('PENDING', 'PROCESSING', 'PAID', 'FAILED', 'REVERSED'))
    );
END;
GO

IF OBJECT_ID('payroll.PayslipApprovals', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipApprovals
    (
        ApprovalId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,
        ApprovedBy INT NOT NULL,

        ApprovalStatus NVARCHAR(30) NOT NULL,
        ApprovedAt DATETIME2(0) NULL,
        Comments NVARCHAR(500) NULL,

        CONSTRAINT PK_PayslipApprovals
            PRIMARY KEY (ApprovalId),

        CONSTRAINT FK_PayslipApprovals_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT FK_PayslipApprovals_Users
            FOREIGN KEY (ApprovedBy)
            REFERENCES security.Users(UserId),

        CONSTRAINT CK_PayslipApprovals_Status
            CHECK (ApprovalStatus IN ('APPROVED', 'REJECTED', 'PENDING'))
    );
END;
GO

IF OBJECT_ID('payroll.PayslipAdjustments', 'U') IS NULL
BEGIN
    CREATE TABLE payroll.PayslipAdjustments
    (
        AdjustmentId INT IDENTITY(1,1) NOT NULL,
        PayslipId INT NOT NULL,

        AdjustmentType NVARCHAR(30) NOT NULL,
        Amount DECIMAL(19,4) NOT NULL,
        Reason NVARCHAR(500) NOT NULL,

        CreatedAt DATETIME2(0) NOT NULL
            CONSTRAINT DF_PayslipAdjustments_CreatedAt
            DEFAULT SYSUTCDATETIME(),

        CreatedBy INT NOT NULL,

        CONSTRAINT PK_PayslipAdjustments
            PRIMARY KEY (AdjustmentId),

        CONSTRAINT FK_PayslipAdjustments_Payslips
            FOREIGN KEY (PayslipId)
            REFERENCES payroll.Payslips(PayslipId),

        CONSTRAINT FK_PayslipAdjustments_Users
            FOREIGN KEY (CreatedBy)
            REFERENCES security.Users(UserId),

        CONSTRAINT CK_PayslipAdjustments_Type
            CHECK (AdjustmentType IN ('EARNING', 'DEDUCTION', 'CORRECTION')),

        CONSTRAINT CK_PayslipAdjustments_Amount
            CHECK (Amount > 0)
    );
END;
GO

-- 9. STANDARD AUDIT COLUMNS
--
-- All tables in the application schemas use:
-- CreatedAt : UTC timestamp when the row was created.
-- UpdatedAt : UTC timestamp of the most recent modification (NULL until updated).
--
-- Existing columns are preserved. Missing columns are added, making this
-- section safe to run more than once.
-- For existing rows, a newly added CreatedAt is populated with the migration time.

IF COL_LENGTH('attendance.AttendanceRecords', 'CreatwhyedAt') IS NOT NULL
   AND COL_LENGTH('attendance.AttendanceRecords', 'CreatedAt') IS NULL
BEGIN
    EXEC sys.sp_rename
        @objname = N'attendance.AttendanceRecords.CreatwhyedAt',
        @newname = N'CreatedAt',
        @objtype = N'COLUMN';
END;
GO

DECLARE @AuditSchemaName SYSNAME;
DECLARE @AuditTableName SYSNAME;
DECLARE @AuditQualifiedTable NVARCHAR(300);
DECLARE @AuditCreatedConstraint SYSNAME;
DECLARE @AuditSQL NVARCHAR(MAX);

DECLARE AuditTableCursor CURSOR LOCAL FAST_FORWARD FOR
SELECT
    s.name,
    t.name
FROM sys.tables AS t
INNER JOIN sys.schemas AS s
    ON t.schema_id = s.schema_id
WHERE s.name IN
(
    'core',
    'hr',
    'attendance',
    'payroll',
    'config',
    'security'
);

OPEN AuditTableCursor;

FETCH NEXT FROM AuditTableCursor
INTO @AuditSchemaName, @AuditTableName;

WHILE @@FETCH_STATUS = 0
BEGIN
    SET @AuditQualifiedTable =
        QUOTENAME(@AuditSchemaName) + N'.' + QUOTENAME(@AuditTableName);

    SET @AuditCreatedConstraint =
        N'DF_' + @AuditSchemaName + N'_' + @AuditTableName + N'_CreatedAt';

    SET @AuditSQL = N'
        IF COL_LENGTH(N''' + @AuditSchemaName + N'.' + @AuditTableName + N''', N''CreatedAt'') IS NULL
        BEGIN
            ALTER TABLE ' + @AuditQualifiedTable + N'
            ADD CreatedAt DATETIME2(0) NOT NULL
                CONSTRAINT ' + QUOTENAME(@AuditCreatedConstraint) + N'
                DEFAULT SYSUTCDATETIME()
                WITH VALUES;
        END;

        IF COL_LENGTH(N''' + @AuditSchemaName + N'.' + @AuditTableName + N''', N''UpdatedAt'') IS NULL
        BEGIN
            ALTER TABLE ' + @AuditQualifiedTable + N'
            ADD UpdatedAt DATETIME2(0) NULL;
        END;
    ';

    EXEC sys.sp_executesql @AuditSQL;

    FETCH NEXT FROM AuditTableCursor
    INTO @AuditSchemaName, @AuditTableName;
END;

CLOSE AuditTableCursor;
DEALLOCATE AuditTableCursor;

PRINT 'Audit columns successfully checked and standardized.';
GO

-- 10. INDEXES

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Branches_CompanyId'
      AND object_id = OBJECT_ID('core.Branches')
)
    CREATE INDEX IX_Branches_CompanyId
    ON core.Branches(CompanyId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Employees_CompanyId'
      AND object_id = OBJECT_ID('hr.Employees')
)
    CREATE INDEX IX_Employees_CompanyId
    ON hr.Employees(CompanyId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Employees_BranchId'
      AND object_id = OBJECT_ID('hr.Employees')
)
    CREATE INDEX IX_Employees_BranchId
    ON hr.Employees(BranchId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Timesheets_Employee_WorkDate'
      AND object_id = OBJECT_ID('attendance.Timesheets')
)
    CREATE INDEX IX_Timesheets_Employee_WorkDate
    ON attendance.Timesheets(EmployeeId, WorkDate);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_PayrollPeriods_Company'
      AND object_id = OBJECT_ID('payroll.PayrollPeriods')
)
    CREATE INDEX IX_PayrollPeriods_Company
    ON payroll.PayrollPeriods(CompanyId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_PayrollRuns_Period'
      AND object_id = OBJECT_ID('payroll.PayrollRuns')
)
    CREATE INDEX IX_PayrollRuns_Period
    ON payroll.PayrollRuns(PeriodId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Payslips_Employee'
      AND object_id = OBJECT_ID('payroll.Payslips')
)
    CREATE INDEX IX_Payslips_Employee
    ON payroll.Payslips(EmployeeId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Payslips_Run'
      AND object_id = OBJECT_ID('payroll.Payslips')
)
    CREATE INDEX IX_Payslips_Run
    ON payroll.Payslips(PayrollRunId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_PayslipPayments_Payslip'
      AND object_id = OBJECT_ID('payroll.PayslipPayments')
)
    CREATE INDEX IX_PayslipPayments_Payslip
    ON payroll.PayslipPayments(PayslipId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_Timesheets_ScheduleId'
      AND object_id = OBJECT_ID('attendance.Timesheets')
)
    CREATE INDEX IX_Timesheets_ScheduleId
    ON attendance.Timesheets(ScheduleId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_WorkScheduleBreaks_ScheduleId'
      AND object_id = OBJECT_ID('attendance.WorkScheduleBreaks')
)
    CREATE INDEX IX_WorkScheduleBreaks_ScheduleId
    ON attendance.WorkScheduleBreaks(ScheduleId);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_EmployeeScheduleAssignments_Employee_Dates'
      AND object_id = OBJECT_ID('attendance.EmployeeScheduleAssignments')
)
    CREATE INDEX IX_EmployeeScheduleAssignments_Employee_Dates
    ON attendance.EmployeeScheduleAssignments(EmployeeId, EffectiveFrom, EffectiveTo);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_EmployeeBreaks_Timesheet_BreakStart'
      AND object_id = OBJECT_ID('attendance.EmployeeBreaks')
)
    CREATE INDEX IX_EmployeeBreaks_Timesheet_BreakStart
    ON attendance.EmployeeBreaks(TimesheetId, BreakStart);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_CompanyBreakPolicies_Company_EffectiveDates'
      AND object_id = OBJECT_ID('attendance.CompanyBreakPolicies')
)
    CREATE INDEX IX_CompanyBreakPolicies_Company_EffectiveDates
    ON attendance.CompanyBreakPolicies(CompanyId, EffectiveFrom, EffectiveTo)
    INCLUDE (IsActive);
GO

IF NOT EXISTS (
    SELECT 1 FROM sys.indexes
    WHERE name = 'IX_CompanyBreakPolicyRules_Policy_WorkMinutes'
      AND object_id = OBJECT_ID('attendance.CompanyBreakPolicyRules')
)
    CREATE INDEX IX_CompanyBreakPolicyRules_Policy_WorkMinutes
    ON attendance.CompanyBreakPolicyRules(BreakPolicyId, MinimumWorkMinutes, MaximumWorkMinutes);
GO

-- 11. VERIFICATION

SELECT
    s.name AS SchemaName,
    t.name AS TableName
FROM sys.tables t
INNER JOIN sys.schemas s
    ON t.schema_id = s.schema_id
WHERE s.name IN (
    'core',
    'hr',
    'attendance',
    'payroll',
    'config',
    'security'
)
ORDER BY
    s.name,
    t.name;
GO

SELECT
    COUNT(*) AS TotalTables
FROM sys.tables t
INNER JOIN sys.schemas s
    ON t.schema_id = s.schema_id
WHERE s.name IN (
    'core',
    'hr',
    'attendance',
    'payroll',
    'config',
    'security'
);
GO

-- Break-policy and break-tracking verification
SELECT
    OBJECT_SCHEMA_NAME(object_id) AS SchemaName,
    name AS TableName
FROM sys.tables
WHERE object_id IN
(
    OBJECT_ID('attendance.WorkSchedules'),
    OBJECT_ID('attendance.WorkScheduleBreaks'),
    OBJECT_ID('attendance.EmployeeScheduleAssignments'),
    OBJECT_ID('attendance.EmployeeBreaks'),
    OBJECT_ID('attendance.CompanyBreakPolicies'),
    OBJECT_ID('attendance.CompanyBreakPolicyRules')
)
ORDER BY name;
GO

SELECT
    t.name AS TableName,
    c.name AS ColumnName,
    TYPE_NAME(c.user_type_id) AS DataType,
    c.is_nullable AS IsNullable,
    c.is_computed AS IsComputed
FROM sys.columns AS c
INNER JOIN sys.tables AS t
    ON c.object_id = t.object_id
WHERE c.object_id IN
(
    OBJECT_ID('attendance.Timesheets'),
    OBJECT_ID('attendance.EmployeeBreaks'),
    OBJECT_ID('attendance.WorkScheduleBreaks')
)
ORDER BY t.name, c.column_id;
GO
