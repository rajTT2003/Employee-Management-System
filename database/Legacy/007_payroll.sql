



-- =======================================================
-- 8. PAYROLL SCHEMA
-- Payroll processing and payments
-- =======================================================

-- -------------------------------------------------------
-- Payroll Periods
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payroll Runs
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslips
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Earnings
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Deductions
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Statutory Deductions
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Payments
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Approvals
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Payslip Adjustments
-- -------------------------------------------------------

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
