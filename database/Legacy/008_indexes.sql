

-- =======================================================
-- 9. INDEXES
-- Commonly queried foreign keys and lookup columns
-- =======================================================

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


-- =======================================================
-- 10. VERIFICATION
-- =======================================================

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

-- Verify table count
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
