-- UP
DECLARE @CountryCode CHAR(2) = 'JM';
DECLARE @CompanyId INT;
DECLARE @BranchId INT;
DECLARE @AddressId INT;
DECLARE @TaxRuleId INT;
DECLARE @PayeComponentId INT;
DECLARE @NisComponentId INT;
DECLARE @NhtComponentId INT;
DECLARE @EducationTaxComponentId INT;
DECLARE @MonthlyFrequencyId INT;
DECLARE @BasicSalaryEarningTypeId INT;
DECLARE @CreditUnionDeductionTypeId INT;
DECLARE @PayrollPeriodId INT;
DECLARE @PayrollRunId INT;
DECLARE @AdminUserId INT;

-- Source for the 2026 tax figures:
-- https://jm.icalculator.com/income-tax-rates/2026.html
-- Values are seeded for demonstration and should be verified against official
-- Jamaica Tax Administration guidance before production use.
MERGE config.TaxRules AS target
USING (
    VALUES
    (
        @CountryCode,
        'Jamaica Personal Income Tax 2026',
        'INCOME_TAX',
        '2026-01-01',
        '2026-12-31',
        1
    )
) AS source
(
    CountryCode,
    TaxName,
    TaxType,
    EffectiveFrom,
    EffectiveTo,
    IsActive
)
ON target.CountryCode = source.CountryCode
   AND target.TaxName = source.TaxName
   AND target.EffectiveFrom = source.EffectiveFrom
WHEN NOT MATCHED THEN
    INSERT
    (
        CountryCode,
        TaxName,
        TaxType,
        EffectiveFrom,
        EffectiveTo,
        IsActive
    )
    VALUES
    (
        source.CountryCode,
        source.TaxName,
        source.TaxType,
        source.EffectiveFrom,
        source.EffectiveTo,
        source.IsActive
    );

SELECT @TaxRuleId = TaxRuleId
FROM config.TaxRules
WHERE CountryCode = @CountryCode
  AND TaxName = 'Jamaica Personal Income Tax 2026'
  AND EffectiveFrom = '2026-01-01';

MERGE config.TaxBrackets AS target
USING (
    VALUES
    (@TaxRuleId, 0, 1876614, 0),
    (@TaxRuleId, 1876614, 6000000, 25),
    (@TaxRuleId, 6000000, NULL, 30)
) AS source
(
    TaxRuleId,
    LowerLimit,
    UpperLimit,
    RatePercent
)
ON target.TaxRuleId = source.TaxRuleId
   AND target.LowerLimit = source.LowerLimit
WHEN NOT MATCHED THEN
    INSERT
    (
        TaxRuleId,
        LowerLimit,
        UpperLimit,
        RatePercent
    )
    VALUES
    (
        source.TaxRuleId,
        source.LowerLimit,
        source.UpperLimit,
        source.RatePercent
    );

MERGE config.TaxRuleComponents AS target
USING (
    VALUES
    (
        @TaxRuleId,
        'Jamaica Employee PAYE',
        'BRACKET',
        'ANNUAL_TAXABLE_INCOME',
        NULL,
        1876614,
        NULL
    ),
    (
        @TaxRuleId,
        'Jamaica Employee NIS',
        'PERCENTAGE',
        'GROSS_PAY',
        3,
        NULL,
        5000000
    ),
    (
        @TaxRuleId,
        'Jamaica Employee NHT',
        'PERCENTAGE',
        'GROSS_PAY',
        2,
        NULL,
        NULL
    ),
    (
        @TaxRuleId,
        'Jamaica Employee Education Tax',
        'PERCENTAGE',
        'GROSS_PAY',
        2.25,
        NULL,
        NULL
    ),
    (
        @TaxRuleId,
        'Jamaica Employee HEART',
        'PERCENTAGE',
        'GROSS_PAY',
        0,
        NULL,
        NULL
    )
) AS source
(
    TaxRuleId,
    ComponentName,
    CalculationType,
    CalculationBasis,
    RatePercent,
    AnnualThreshold,
    AnnualCap
)
ON target.TaxRuleId = source.TaxRuleId
   AND target.ComponentName = source.ComponentName
WHEN NOT MATCHED THEN
    INSERT
    (
        TaxRuleId,
        ComponentName,
        CalculationType,
        CalculationBasis,
        RatePercent,
        AnnualThreshold,
        AnnualCap
    )
    VALUES
    (
        source.TaxRuleId,
        source.ComponentName,
        source.CalculationType,
        source.CalculationBasis,
        source.RatePercent,
        source.AnnualThreshold,
        source.AnnualCap
    );

SELECT @PayeComponentId = ComponentId
FROM config.TaxRuleComponents
WHERE TaxRuleId = @TaxRuleId
  AND ComponentName = 'Jamaica Employee PAYE';

SELECT @NisComponentId = ComponentId
FROM config.TaxRuleComponents
WHERE TaxRuleId = @TaxRuleId
  AND ComponentName = 'Jamaica Employee NIS';

SELECT @NhtComponentId = ComponentId
FROM config.TaxRuleComponents
WHERE TaxRuleId = @TaxRuleId
  AND ComponentName = 'Jamaica Employee NHT';

SELECT @EducationTaxComponentId = ComponentId
FROM config.TaxRuleComponents
WHERE TaxRuleId = @TaxRuleId
  AND ComponentName = 'Jamaica Employee Education Tax';

MERGE core.Addresses AS target
USING (
    VALUES
    (
        @CountryCode,
        '14 Harbour Street',
        'Kingston',
        'Kingston',
        'JMAKN01'
    )
) AS source
(
    CountryCode,
    StreetAddress,
    City,
    Parish,
    PostalCode
)
ON target.CountryCode = source.CountryCode
   AND target.StreetAddress = source.StreetAddress
WHEN NOT MATCHED THEN
    INSERT
    (
        CountryCode,
        StreetAddress,
        City,
        Parish,
        PostalCode
    )
    VALUES
    (
        source.CountryCode,
        source.StreetAddress,
        source.City,
        source.Parish,
        source.PostalCode
    );

SELECT @AddressId = AddressId
FROM core.Addresses
WHERE CountryCode = @CountryCode
  AND StreetAddress = '14 Harbour Street';

MERGE core.Companies AS target
USING (
    VALUES
    (
        'Caribbean Demo Holdings Limited',
        'DEM-JM-2026-001',
        'JMD'
    )
) AS source
(
    CompanyName,
    RegistrationNumber,
    CurrencyCode
)
ON target.CompanyName = source.CompanyName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyName,
        RegistrationNumber,
        CurrencyCode
    )
    VALUES
    (
        source.CompanyName,
        source.RegistrationNumber,
        source.CurrencyCode
    );

SELECT @CompanyId = CompanyId
FROM core.Companies
WHERE CompanyName = 'Caribbean Demo Holdings Limited';

MERGE core.Branches AS target
USING (
    VALUES
    (@CompanyId, @AddressId, 'Kingston Headquarters', 1)
) AS source
(
    CompanyId,
    AddressId,
    BranchName,
    IsActive
)
ON target.CompanyId = source.CompanyId
   AND target.BranchName = source.BranchName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        AddressId,
        BranchName,
        IsActive
    )
    VALUES
    (
        source.CompanyId,
        source.AddressId,
        source.BranchName,
        source.IsActive
    );

SELECT @BranchId = BranchId
FROM core.Branches
WHERE CompanyId = @CompanyId
  AND BranchName = 'Kingston Headquarters';

MERGE hr.Departments AS target
USING (
    VALUES
    (@CompanyId, 'Human Resources'),
    (@CompanyId, 'Finance'),
    (@CompanyId, 'Information Technology'),
    (@CompanyId, 'Operations')
) AS source
(
    CompanyId,
    DepartmentName
)
ON target.CompanyId = source.CompanyId
   AND target.DepartmentName = source.DepartmentName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        DepartmentName
    )
    VALUES
    (
        source.CompanyId,
        source.DepartmentName
    );

MERGE hr.Positions AS target
USING (
    VALUES
    (@CompanyId, 'HR Manager'),
    (@CompanyId, 'Payroll Analyst'),
    (@CompanyId, 'Software Developer'),
    (@CompanyId, 'Operations Coordinator'),
    (@CompanyId, 'Accounts Officer')
) AS source
(
    CompanyId,
    PositionName
)
ON target.CompanyId = source.CompanyId
   AND target.PositionName = source.PositionName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        PositionName
    )
    VALUES
    (
        source.CompanyId,
        source.PositionName
    );

MERGE config.EarningTypes AS target
USING (
    VALUES
    ('Basic Salary', 1, 1, 1),
    ('Overtime', 1.5, 1, 1)
) AS source
(
    EarningName,
    RateMultiplier,
    IsTaxable,
    IsActive
)
ON target.EarningName = source.EarningName
WHEN NOT MATCHED THEN
    INSERT
    (
        EarningName,
        RateMultiplier,
        IsTaxable,
        IsActive
    )
    VALUES
    (
        source.EarningName,
        source.RateMultiplier,
        source.IsTaxable,
        source.IsActive
    );

MERGE config.DeductionTypes AS target
USING (
    VALUES
    ('Credit Union', 'FIXED', 0, 1)
) AS source
(
    DeductionName,
    CalculationType,
    IsPreTax,
    IsActive
)
ON target.DeductionName = source.DeductionName
WHEN NOT MATCHED THEN
    INSERT
    (
        DeductionName,
        CalculationType,
        IsPreTax,
        IsActive
    )
    VALUES
    (
        source.DeductionName,
        source.CalculationType,
        source.IsPreTax,
        source.IsActive
    );

SELECT @BasicSalaryEarningTypeId = EarningTypeId
FROM config.EarningTypes
WHERE EarningName = 'Basic Salary';

SELECT @CreditUnionDeductionTypeId = DeductionTypeId
FROM config.DeductionTypes
WHERE DeductionName = 'Credit Union';

MERGE config.PayrollSettings AS target
USING (
    VALUES
    (@CompanyId, 'TaxYear', '2026'),
    (@CompanyId, 'Currency', 'JMD'),
    (@CompanyId, 'PAYEReference', 'Jamaica 2026 iCalculator table'),
    (@CompanyId, 'PayrollPeriod', 'Monthly')
) AS source
(
    CompanyId,
    SettingName,
    SettingValue
)
ON target.CompanyId = source.CompanyId
   AND target.SettingName = source.SettingName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        SettingName,
        SettingValue
    )
    VALUES
    (
        source.CompanyId,
        source.SettingName,
        source.SettingValue
    );

MERGE config.SystemSettings AS target
USING (
    VALUES
    ('DefaultCurrency', 'JMD'),
    ('DefaultCountry', 'JM')
) AS source
(
    SettingName,
    SettingValue
)
ON target.SettingName = source.SettingName
WHEN NOT MATCHED THEN
    INSERT
    (
        SettingName,
        SettingValue
    )
    VALUES
    (
        source.SettingName,
        source.SettingValue
    );

MERGE security.Users AS target
USING (
    VALUES
    (
        'hr.manager.demo@example.invalid',
        '$2b$12$3v2b.lIcFvS5IiJaMtdmiujjBwPWg1cYT.uYfRphjrn6eLyIGIfJC',
        1
    ),
    (
        'payroll.manager.demo@example.invalid',
        '$2b$12$3v2b.lIcFvS5IiJaMtdmiujjBwPWg1cYT.uYfRphjrn6eLyIGIfJC',
        1
    ),
    (
        'employee1.demo@example.invalid',
        '$2b$12$3v2b.lIcFvS5IiJaMtdmiujjBwPWg1cYT.uYfRphjrn6eLyIGIfJC',
        1
    ),
    (
        'employee2.demo@example.invalid',
        '$2b$12$3v2b.lIcFvS5IiJaMtdmiujjBwPWg1cYT.uYfRphjrn6eLyIGIfJC',
        1
    ),
    (
        'employee3.demo@example.invalid',
        '$2b$12$3v2b.lIcFvS5IiJaMtdmiujjBwPWg1cYT.uYfRphjrn6eLyIGIfJC',
        1
    )
) AS source
(
    Email,
    PasswordHash,
    IsActive
)
ON target.Email = source.Email
WHEN NOT MATCHED THEN
    INSERT
    (
        Email,
        PasswordHash,
        IsActive
    )
    VALUES
    (
        source.Email,
        source.PasswordHash,
        source.IsActive
    );

SELECT @AdminUserId = UserId
FROM security.Users
WHERE Email = 'rajairethomas10@gmail.com';

MERGE hr.Employees AS target
USING (
    VALUES
    (@CompanyId, @BranchId, 'EMP-2026-001', 'Jordan', 'Morris', 'employee1.demo@example.invalid', '2024-01-08', 'ACTIVE'),
    (@CompanyId, @BranchId, 'EMP-2026-002', 'Amaya', 'Reid', 'employee2.demo@example.invalid', '2023-04-17', 'ACTIVE'),
    (@CompanyId, @BranchId, 'EMP-2026-003', 'Kofi', 'Campbell', 'employee3.demo@example.invalid', '2025-02-10', 'ACTIVE'),
    (@CompanyId, @BranchId, 'EMP-2026-004', 'Shanice', 'Brown', 'hr.manager.demo@example.invalid', '2022-09-05', 'ACTIVE'),
    (@CompanyId, @BranchId, 'EMP-2026-005', 'Daniel', 'Clarke', 'payroll.manager.demo@example.invalid', '2021-11-15', 'ACTIVE')
) AS source
(
    CompanyId,
    BranchId,
    EmployeeNumber,
    FirstName,
    LastName,
    Email,
    HireDate,
    EmploymentStatus
)
ON target.CompanyId = source.CompanyId
   AND target.EmployeeNumber = source.EmployeeNumber
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        BranchId,
        AddressId,
        EmployeeNumber,
        FirstName,
        LastName,
        Email,
        HireDate,
        EmploymentStatus
    )
    VALUES
    (
        source.CompanyId,
        source.BranchId,
        NULL,
        source.EmployeeNumber,
        source.FirstName,
        source.LastName,
        source.Email,
        source.HireDate,
        source.EmploymentStatus
    );

MERGE security.CompanyUsers AS target
USING (
    SELECT @CompanyId, u.UserId, e.EmployeeId
    FROM security.Users u
    LEFT JOIN hr.Employees e
        ON e.Email = u.Email
       AND e.CompanyId = @CompanyId
    WHERE u.Email IN
    (
        'rajairethomas10@gmail.com',
        'hr.manager.demo@example.invalid',
        'payroll.manager.demo@example.invalid',
        'employee1.demo@example.invalid',
        'employee2.demo@example.invalid',
        'employee3.demo@example.invalid'
    )
) AS source
(
    CompanyId,
    UserId,
    EmployeeId
)
ON target.CompanyId = source.CompanyId
   AND target.UserId = source.UserId
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        UserId,
        EmployeeId,
        IsActive
    )
    VALUES
    (
        source.CompanyId,
        source.UserId,
        source.EmployeeId,
        1
    );

MERGE security.UserRoles AS target
USING (
    SELECT u.UserId, r.RoleId
    FROM security.Users u
    INNER JOIN security.Roles r
        ON
        (
            (u.Email = 'hr.manager.demo@example.invalid' AND r.RoleName = 'HR Manager')
            OR
            (u.Email = 'payroll.manager.demo@example.invalid' AND r.RoleName = 'Payroll Manager')
            OR
            (u.Email LIKE 'employee%.demo@example.invalid' AND r.RoleName = 'Employee')
        )
) AS source
(
    UserId,
    RoleId
)
ON target.UserId = source.UserId
   AND target.RoleId = source.RoleId
WHEN NOT MATCHED THEN
    INSERT
    (
        UserId,
        RoleId
    )
    VALUES
    (
        source.UserId,
        source.RoleId
    );

MERGE hr.EmployeeAssignments AS target
USING (
    SELECT
        e.EmployeeId,
        @BranchId,
        d.DepartmentId,
        p.PositionId,
        '2026-01-01',
        NULL,
        1
    FROM hr.Employees e
    INNER JOIN hr.Departments d
        ON d.CompanyId = @CompanyId
       AND d.DepartmentName =
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 'Operations'
                WHEN 'EMP-2026-002' THEN 'Finance'
                WHEN 'EMP-2026-003' THEN 'Information Technology'
                WHEN 'EMP-2026-004' THEN 'Human Resources'
                WHEN 'EMP-2026-005' THEN 'Finance'
            END
    INNER JOIN hr.Positions p
        ON p.CompanyId = @CompanyId
       AND p.PositionName =
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 'Operations Coordinator'
                WHEN 'EMP-2026-002' THEN 'Accounts Officer'
                WHEN 'EMP-2026-003' THEN 'Software Developer'
                WHEN 'EMP-2026-004' THEN 'HR Manager'
                WHEN 'EMP-2026-005' THEN 'Payroll Analyst'
            END
    WHERE e.CompanyId = @CompanyId
) AS source
(
    EmployeeId,
    BranchId,
    DepartmentId,
    PositionId,
    EffectiveFrom,
    EffectiveTo,
    IsPrimary
)
ON target.EmployeeId = source.EmployeeId
   AND target.EffectiveFrom = source.EffectiveFrom
WHEN NOT MATCHED THEN
    INSERT
    (
        EmployeeId,
        BranchId,
        DepartmentId,
        PositionId,
        EffectiveFrom,
        EffectiveTo,
        IsPrimary
    )
    VALUES
    (
        source.EmployeeId,
        source.BranchId,
        source.DepartmentId,
        source.PositionId,
        source.EffectiveFrom,
        source.EffectiveTo,
        source.IsPrimary
    );

SELECT @MonthlyFrequencyId = PayFrequencyId
FROM config.PayFrequencies
WHERE FrequencyName = 'Monthly';

MERGE hr.EmployeeCompensations AS target
USING (
    VALUES
    (
        'EMP-2026-001',
        'SALARY',
        69333.33,
        @MonthlyFrequencyId,
        'JMD',
        '2026-01-01'
    ),
    (
        'EMP-2026-002',
        'SALARY',
        120000,
        @MonthlyFrequencyId,
        'JMD',
        '2026-01-01'
    ),
    (
        'EMP-2026-003',
        'SALARY',
        180000,
        @MonthlyFrequencyId,
        'JMD',
        '2026-01-01'
    ),
    (
        'EMP-2026-004',
        'SALARY',
        300000,
        @MonthlyFrequencyId,
        'JMD',
        '2026-01-01'
    ),
    (
        'EMP-2026-005',
        'SALARY',
        550000,
        @MonthlyFrequencyId,
        'JMD',
        '2026-01-01'
    )
) AS source
(
    EmployeeNumber,
    PayType,
    BaseRate,
    PayFrequencyId,
    CurrencyCode,
    EffectiveFrom
)
ON target.EmployeeId =
   (
       SELECT EmployeeId
       FROM hr.Employees
       WHERE CompanyId = @CompanyId
         AND EmployeeNumber = source.EmployeeNumber
   )
   AND target.EffectiveFrom = source.EffectiveFrom
WHEN NOT MATCHED THEN
    INSERT
    (
        EmployeeId,
        PayType,
        BaseRate,
        PayFrequencyId,
        CurrencyCode,
        EffectiveFrom
    )
    VALUES
    (
        (
            SELECT EmployeeId
            FROM hr.Employees
            WHERE CompanyId = @CompanyId
              AND EmployeeNumber = source.EmployeeNumber
        ),
        source.PayType,
        source.BaseRate,
        source.PayFrequencyId,
        source.CurrencyCode,
        source.EffectiveFrom
    );

MERGE hr.EmployeeDeductions AS target
USING (
    SELECT
        e.EmployeeId,
        @CreditUnionDeductionTypeId,
        5000,
        'MONTHLY',
        '2026-01-01',
        NULL,
        1
    FROM hr.Employees e
    WHERE e.CompanyId = @CompanyId
      AND e.EmployeeNumber IN
      (
          'EMP-2026-002',
          'EMP-2026-004'
      )
) AS source
(
    EmployeeId,
    DeductionTypeId,
    AmountOrRate,
    Frequency,
    StartDate,
    EndDate,
    IsActive
)
ON target.EmployeeId = source.EmployeeId
   AND target.DeductionTypeId = source.DeductionTypeId
WHEN NOT MATCHED THEN
    INSERT
    (
        EmployeeId,
        DeductionTypeId,
        AmountOrRate,
        Frequency,
        StartDate,
        EndDate,
        IsActive
    )
    VALUES
    (
        source.EmployeeId,
        source.DeductionTypeId,
        source.AmountOrRate,
        source.Frequency,
        source.StartDate,
        source.EndDate,
        source.IsActive
    );

MERGE attendance.LeaveTypes AS target
USING (
    VALUES
    (@CompanyId, 'Annual Leave', 1),
    (@CompanyId, 'Sick Leave', 1)
) AS source
(
    CompanyId,
    LeaveName,
    IsPaid
)
ON target.CompanyId = source.CompanyId
   AND target.LeaveName = source.LeaveName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        LeaveName,
        IsPaid
    )
    VALUES
    (
        source.CompanyId,
        source.LeaveName,
        source.IsPaid
    );

MERGE attendance.WorkSchedules AS target
USING (
    VALUES
    (@CompanyId, 'Standard 8 Hour Day', '08:00', '17:00', 8)
) AS source
(
    CompanyId,
    ScheduleName,
    StartTime,
    EndTime,
    HoursPerDay
)
ON target.CompanyId = source.CompanyId
   AND target.ScheduleName = source.ScheduleName
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        ScheduleName,
        StartTime,
        EndTime,
        HoursPerDay
    )
    VALUES
    (
        source.CompanyId,
        source.ScheduleName,
        source.StartTime,
        source.EndTime,
        source.HoursPerDay
    );

MERGE attendance.EmployeeScheduleAssignments AS target
USING (
    SELECT
        e.EmployeeId,
        s.ScheduleId,
        '2026-01-01',
        NULL
    FROM hr.Employees e
    CROSS JOIN attendance.WorkSchedules s
    WHERE e.CompanyId = @CompanyId
      AND s.CompanyId = @CompanyId
      AND s.ScheduleName = 'Standard 8 Hour Day'
) AS source
(
    EmployeeId,
    ScheduleId,
    EffectiveFrom,
    EffectiveTo
)
ON target.EmployeeId = source.EmployeeId
   AND target.ScheduleId = source.ScheduleId
   AND target.EffectiveFrom = source.EffectiveFrom
WHEN NOT MATCHED THEN
    INSERT
    (
        EmployeeId,
        ScheduleId,
        EffectiveFrom,
        EffectiveTo
    )
    VALUES
    (
        source.EmployeeId,
        source.ScheduleId,
        source.EffectiveFrom,
        source.EffectiveTo
    );

MERGE attendance.PublicHolidays AS target
USING (
    VALUES
    (@CountryCode, '2026-01-01', 'New Year''s Day'),
    (@CountryCode, '2026-02-18', 'Ash Wednesday'),
    (@CountryCode, '2026-04-03', 'Good Friday'),
    (@CountryCode, '2026-04-06', 'Easter Monday'),
    (@CountryCode, '2026-05-23', 'Labour Day'),
    (@CountryCode, '2026-08-01', 'Emancipation Day'),
    (@CountryCode, '2026-08-06', 'Independence Day'),
    (@CountryCode, '2026-10-19', 'National Heroes Day'),
    (@CountryCode, '2026-12-25', 'Christmas Day'),
    (@CountryCode, '2026-12-26', 'Boxing Day')
) AS source
(
    CountryCode,
    HolidayDate,
    HolidayName
)
ON target.CountryCode = source.CountryCode
   AND target.HolidayDate = source.HolidayDate
WHEN NOT MATCHED THEN
    INSERT
    (
        CountryCode,
        HolidayDate,
        HolidayName
    )
    VALUES
    (
        source.CountryCode,
        source.HolidayDate,
        source.HolidayName
    );

MERGE attendance.EmployeeLeaves AS target
USING (
    SELECT
        e.EmployeeId,
        lt.LeaveTypeId,
        '2026-12-14',
        '2026-12-15',
        'APPROVED',
        @AdminUserId,
        '2026-11-20',
        'Annual leave demo'
    FROM hr.Employees e
    INNER JOIN attendance.LeaveTypes lt
        ON lt.CompanyId = @CompanyId
       AND lt.LeaveName = 'Annual Leave'
    WHERE e.CompanyId = @CompanyId
      AND e.EmployeeNumber = 'EMP-2026-002'
) AS source
(
    EmployeeId,
    LeaveTypeId,
    StartDate,
    EndDate,
    Status,
    ApprovedBy,
    ApprovedAt,
    Reason
)
ON target.EmployeeId = source.EmployeeId
   AND target.StartDate = source.StartDate
   AND target.EndDate = source.EndDate
WHEN NOT MATCHED THEN
    INSERT
    (
        EmployeeId,
        LeaveTypeId,
        StartDate,
        EndDate,
        Status,
        ApprovedBy,
        ApprovedAt,
        Reason
    )
    VALUES
    (
        source.EmployeeId,
        source.LeaveTypeId,
        source.StartDate,
        source.EndDate,
        source.Status,
        source.ApprovedBy,
        source.ApprovedAt,
        source.Reason
    );

INSERT INTO attendance.AttendanceRecords
(
    EmployeeId,
    AttendanceDate,
    AttendanceStatus,
    ClockIn,
    ClockOut
)
SELECT
    e.EmployeeId,
    d.WorkDate,
    'PRESENT',
    DATEADD(MINUTE, 480, CAST(d.WorkDate AS DATETIME2(0))),
    DATEADD(MINUTE, 1020, CAST(d.WorkDate AS DATETIME2(0)))
FROM hr.Employees e
CROSS JOIN
(
    VALUES
    ('2026-12-01'),
    ('2026-12-02'),
    ('2026-12-03'),
    ('2026-12-04'),
    ('2026-12-07')
) AS d(WorkDate)
WHERE e.CompanyId = @CompanyId
  AND NOT EXISTS
  (
      SELECT 1
      FROM attendance.AttendanceRecords ar
      WHERE ar.EmployeeId = e.EmployeeId
        AND ar.AttendanceDate = d.WorkDate
  );

INSERT INTO attendance.Timesheets
(
    EmployeeId,
    EarningTypeId,
    WorkDate,
    ClockIn,
    ClockOut,
    BreakMinutes,
    HoursWorked,
    Status,
    ApprovedBy,
    ApprovedAt
)
SELECT
    e.EmployeeId,
    @BasicSalaryEarningTypeId,
    d.WorkDate,
    DATEADD(MINUTE, 480, CAST(d.WorkDate AS DATETIME2(0))),
    DATEADD(MINUTE, 1020, CAST(d.WorkDate AS DATETIME2(0))),
    60,
    8,
    'APPROVED',
    @AdminUserId,
    '2026-12-08'
FROM hr.Employees e
CROSS JOIN
(
    VALUES
    ('2026-12-01'),
    ('2026-12-02'),
    ('2026-12-03'),
    ('2026-12-04'),
    ('2026-12-07')
) AS d(WorkDate)
WHERE e.CompanyId = @CompanyId
  AND NOT EXISTS
  (
      SELECT 1
      FROM attendance.Timesheets t
      WHERE t.EmployeeId = e.EmployeeId
        AND t.WorkDate = d.WorkDate
  );

MERGE payroll.PayrollPeriods AS target
USING (
    VALUES
    (
        @CompanyId,
        @MonthlyFrequencyId,
        '2026-12-01',
        '2026-12-31',
        '2026-12-31',
        'CLOSED'
    )
) AS source
(
    CompanyId,
    PayFrequencyId,
    PeriodStart,
    PeriodEnd,
    PaymentDate,
    Status
)
ON target.CompanyId = source.CompanyId
   AND target.PeriodStart = source.PeriodStart
   AND target.PeriodEnd = source.PeriodEnd
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        PayFrequencyId,
        PeriodStart,
        PeriodEnd,
        PaymentDate,
        Status
    )
    VALUES
    (
        source.CompanyId,
        source.PayFrequencyId,
        source.PeriodStart,
        source.PeriodEnd,
        source.PaymentDate,
        source.Status
    );

SELECT @PayrollPeriodId = PeriodId
FROM payroll.PayrollPeriods
WHERE CompanyId = @CompanyId
  AND PeriodStart = '2026-12-01'
  AND PeriodEnd = '2026-12-31';

MERGE payroll.PayrollRuns AS target
USING (
    VALUES
    (
        @CompanyId,
        @PayrollPeriodId,
        1,
        'REGULAR',
        'FINALIZED',
        '2026-12-31',
        '2026-12-31',
        @AdminUserId
    )
) AS source
(
    CompanyId,
    PeriodId,
    RunNumber,
    RunType,
    Status,
    StartedAt,
    CompletedAt,
    ProcessedBy
)
ON target.CompanyId = source.CompanyId
   AND target.PeriodId = source.PeriodId
   AND target.RunNumber = source.RunNumber
WHEN NOT MATCHED THEN
    INSERT
    (
        CompanyId,
        PeriodId,
        RunNumber,
        RunType,
        Status,
        StartedAt,
        CompletedAt,
        ProcessedBy
    )
    VALUES
    (
        source.CompanyId,
        source.PeriodId,
        source.RunNumber,
        source.RunType,
        source.Status,
        source.StartedAt,
        source.CompletedAt,
        source.ProcessedBy
    );

SELECT @PayrollRunId = PayrollRunId
FROM payroll.PayrollRuns
WHERE CompanyId = @CompanyId
  AND PeriodId = @PayrollPeriodId
  AND RunNumber = 1;

MERGE payroll.Payslips AS target
USING (
    VALUES
    (@PayrollRunId, 'EMP-2026-001', 69333.33, 5026.67, 64306.66, 0),
    (@PayrollRunId, 'EMP-2026-002', 120000, 13700, 106300, 0),
    (@PayrollRunId, 'EMP-2026-003', 180000, 18953.88, 161046.12, 23615.50),
    (@PayrollRunId, 'EMP-2026-004', 300000, 62753.88, 237246.12, 143615.50),
    (@PayrollRunId, 'EMP-2026-005', 550000, 137778.88, 412221.12, 393615.50)
) AS source
(
    PayrollRunId,
    EmployeeNumber,
    GrossPay,
    TotalDeductions,
    NetPay,
    TaxableIncome
)
ON target.PayrollRunId = source.PayrollRunId
   AND target.EmployeeId =
   (
       SELECT EmployeeId
       FROM hr.Employees
       WHERE CompanyId = @CompanyId
         AND EmployeeNumber = source.EmployeeNumber
   )
WHEN NOT MATCHED THEN
    INSERT
    (
        PayrollRunId,
        EmployeeId,
        CurrencyCode,
        GrossPay,
        TotalDeductions,
        NetPay,
        TaxableIncome,
        Status,
        CalculatedAt
    )
    VALUES
    (
        source.PayrollRunId,
        (
            SELECT EmployeeId
            FROM hr.Employees
            WHERE CompanyId = @CompanyId
              AND EmployeeNumber = source.EmployeeNumber
        ),
        'JMD',
        source.GrossPay,
        source.TotalDeductions,
        source.NetPay,
        source.TaxableIncome,
        'FINALIZED',
        '2026-12-31'
    );

INSERT INTO payroll.PayslipEarnings
(
    PayslipId,
    EarningTypeId,
    Description,
    Quantity,
    RateApplied,
    AmountEarned,
    IsTaxable
)
SELECT
    ps.PayslipId,
    @BasicSalaryEarningTypeId,
    'Basic monthly salary',
    1,
    ec.BaseRate,
    ps.GrossPay,
    1
FROM payroll.Payslips ps
INNER JOIN hr.Employees e
    ON e.EmployeeId = ps.EmployeeId
INNER JOIN hr.EmployeeCompensations ec
    ON ec.EmployeeId = e.EmployeeId
   AND ec.EffectiveFrom = '2026-01-01'
WHERE ps.PayrollRunId = @PayrollRunId
  AND NOT EXISTS
  (
      SELECT 1
      FROM payroll.PayslipEarnings pe
      WHERE pe.PayslipId = ps.PayslipId
  );

INSERT INTO payroll.PayslipStatutoryDeductions
(
    PayslipId,
    ComponentId,
    Description,
    TaxableBasis,
    RateApplied,
    AmountDeducted
)
SELECT
    ps.PayslipId,
    c.ComponentId,
    CASE c.ComponentId
        WHEN @PayeComponentId THEN 'Jamaica Employee PAYE'
        WHEN @NisComponentId THEN 'Jamaica Employee NIS'
        WHEN @NhtComponentId THEN 'Jamaica Employee NHT'
        WHEN @EducationTaxComponentId THEN 'Jamaica Employee Education Tax'
    END,
    CASE
        WHEN c.ComponentId = @PayeComponentId THEN ps.TaxableIncome
        ELSE ps.GrossPay
    END,
    CASE
        WHEN c.ComponentId = @PayeComponentId THEN
            CASE
                WHEN ps.TaxableIncome = 0 THEN 0
                WHEN ps.GrossPay <= 300000 THEN 25
                ELSE 30
            END
        WHEN c.ComponentId = @NisComponentId THEN 3
        WHEN c.ComponentId = @NhtComponentId THEN 2
        WHEN c.ComponentId = @EducationTaxComponentId THEN 2.25
        ELSE 0
    END,
    CASE
        WHEN c.ComponentId = @PayeComponentId THEN
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 0
                WHEN 'EMP-2026-002' THEN 0
                WHEN 'EMP-2026-003' THEN 5903.88
                WHEN 'EMP-2026-004' THEN 35903.88
                WHEN 'EMP-2026-005' THEN 100903.88
            END
        WHEN c.ComponentId = @NisComponentId THEN
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 2080
                WHEN 'EMP-2026-002' THEN 3600
                WHEN 'EMP-2026-003' THEN 5400
                WHEN 'EMP-2026-004' THEN 9000
                WHEN 'EMP-2026-005' THEN 12500
            END
        WHEN c.ComponentId = @NhtComponentId THEN
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 1386.67
                WHEN 'EMP-2026-002' THEN 2400
                WHEN 'EMP-2026-003' THEN 3600
                WHEN 'EMP-2026-004' THEN 6000
                WHEN 'EMP-2026-005' THEN 11000
            END
        WHEN c.ComponentId = @EducationTaxComponentId THEN
            CASE e.EmployeeNumber
                WHEN 'EMP-2026-001' THEN 1560
                WHEN 'EMP-2026-002' THEN 2700
                WHEN 'EMP-2026-003' THEN 4050
                WHEN 'EMP-2026-004' THEN 6750
                WHEN 'EMP-2026-005' THEN 12375
            END
    END
FROM payroll.Payslips ps
INNER JOIN hr.Employees e
    ON e.EmployeeId = ps.EmployeeId
CROSS JOIN
(
    SELECT @PayeComponentId AS ComponentId
    UNION ALL SELECT @NisComponentId
    UNION ALL SELECT @NhtComponentId
    UNION ALL SELECT @EducationTaxComponentId
) c
WHERE ps.PayrollRunId = @PayrollRunId
  AND NOT EXISTS
  (
      SELECT 1
      FROM payroll.PayslipStatutoryDeductions psd
      WHERE psd.PayslipId = ps.PayslipId
  );

INSERT INTO payroll.PayslipDeductions
(
    PayslipId,
    EmployeeDeductionId,
    DeductionTypeId,
    Description,
    AmountDeducted
)
SELECT
    ps.PayslipId,
    ed.EmployeeDeductionId,
    @CreditUnionDeductionTypeId,
    'Monthly credit union deduction',
    ed.AmountOrRate
FROM payroll.Payslips ps
INNER JOIN hr.EmployeeDeductions ed
    ON ed.EmployeeId = ps.EmployeeId
   AND ed.DeductionTypeId = @CreditUnionDeductionTypeId
WHERE ps.PayrollRunId = @PayrollRunId
  AND NOT EXISTS
  (
      SELECT 1
      FROM payroll.PayslipDeductions pd
      WHERE pd.PayslipId = ps.PayslipId
  );

INSERT INTO payroll.PayslipPayments
(
    PayslipId,
    Amount,
    PaymentMethod,
    PaymentReference,
    PaymentDate,
    Status
)
SELECT
    ps.PayslipId,
    ps.NetPay,
    'BANK_TRANSFER',
    'JM-DEMO-' + RIGHT('000000' + CAST(ps.PayslipId AS VARCHAR(6)), 6),
    '2026-12-31',
    'PAID'
FROM payroll.Payslips ps
WHERE ps.PayrollRunId = @PayrollRunId
  AND NOT EXISTS
  (
      SELECT 1
      FROM payroll.PayslipPayments pp
      WHERE pp.PayslipId = ps.PayslipId
  );

INSERT INTO payroll.PayslipApprovals
(
    PayslipId,
    ApprovedBy,
    ApprovalStatus,
    ApprovedAt,
    Comments
)
SELECT
    ps.PayslipId,
    @AdminUserId,
    'APPROVED',
    '2026-12-31',
    '2026 Jamaica demo payroll seed'
FROM payroll.Payslips ps
WHERE ps.PayrollRunId = @PayrollRunId
  AND NOT EXISTS
  (
      SELECT 1
      FROM payroll.PayslipApprovals pa
      WHERE pa.PayslipId = ps.PayslipId
  );

-- DOWN
DECLARE @SeedCompanyId INT;

SELECT @SeedCompanyId = CompanyId
FROM core.Companies
WHERE CompanyName = 'Caribbean Demo Holdings Limited';

DELETE pa
FROM payroll.PayslipApprovals pa
INNER JOIN payroll.Payslips ps
    ON ps.PayslipId = pa.PayslipId
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE pp
FROM payroll.PayslipPayments pp
INNER JOIN payroll.Payslips ps
    ON ps.PayslipId = pp.PayslipId
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE psd
FROM payroll.PayslipStatutoryDeductions psd
INNER JOIN payroll.Payslips ps
    ON ps.PayslipId = psd.PayslipId
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE pd
FROM payroll.PayslipDeductions pd
INNER JOIN payroll.Payslips ps
    ON ps.PayslipId = pd.PayslipId
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE pe
FROM payroll.PayslipEarnings pe
INNER JOIN payroll.Payslips ps
    ON ps.PayslipId = pe.PayslipId
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE ps
FROM payroll.Payslips ps
INNER JOIN payroll.PayrollRuns pr
    ON pr.PayrollRunId = ps.PayrollRunId
WHERE pr.CompanyId = @SeedCompanyId;

DELETE FROM payroll.PayrollRuns
WHERE CompanyId = @SeedCompanyId;

DELETE FROM payroll.PayrollPeriods
WHERE CompanyId = @SeedCompanyId;

DELETE t
FROM attendance.Timesheets t
INNER JOIN hr.Employees e
    ON e.EmployeeId = t.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE ar
FROM attendance.AttendanceRecords ar
INNER JOIN hr.Employees e
    ON e.EmployeeId = ar.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE el
FROM attendance.EmployeeLeaves el
INNER JOIN hr.Employees e
    ON e.EmployeeId = el.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE esa
FROM attendance.EmployeeScheduleAssignments esa
INNER JOIN hr.Employees e
    ON e.EmployeeId = esa.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE FROM attendance.WorkSchedules
WHERE CompanyId = @SeedCompanyId;

DELETE FROM attendance.LeaveTypes
WHERE CompanyId = @SeedCompanyId;

DELETE ph
FROM attendance.PublicHolidays ph
WHERE ph.CountryCode = 'JM'
  AND
  (
      (ph.HolidayDate = '2026-01-01' AND ph.HolidayName = 'New Year''s Day')
      OR (ph.HolidayDate = '2026-02-18' AND ph.HolidayName = 'Ash Wednesday')
      OR (ph.HolidayDate = '2026-04-03' AND ph.HolidayName = 'Good Friday')
      OR (ph.HolidayDate = '2026-04-06' AND ph.HolidayName = 'Easter Monday')
      OR (ph.HolidayDate = '2026-05-23' AND ph.HolidayName = 'Labour Day')
      OR (ph.HolidayDate = '2026-08-01' AND ph.HolidayName = 'Emancipation Day')
      OR (ph.HolidayDate = '2026-08-06' AND ph.HolidayName = 'Independence Day')
      OR (ph.HolidayDate = '2026-10-19' AND ph.HolidayName = 'National Heroes Day')
      OR (ph.HolidayDate = '2026-12-25' AND ph.HolidayName = 'Christmas Day')
      OR (ph.HolidayDate = '2026-12-26' AND ph.HolidayName = 'Boxing Day')
  );

DELETE ed
FROM hr.EmployeeDeductions ed
INNER JOIN hr.Employees e
    ON e.EmployeeId = ed.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE ec
FROM hr.EmployeeCompensations ec
INNER JOIN hr.Employees e
    ON e.EmployeeId = ec.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE ea
FROM hr.EmployeeAssignments ea
INNER JOIN hr.Employees e
    ON e.EmployeeId = ea.EmployeeId
WHERE e.CompanyId = @SeedCompanyId;

DELETE cu
FROM security.CompanyUsers cu
WHERE cu.CompanyId = @SeedCompanyId;

DELETE ur
FROM security.UserRoles ur
INNER JOIN security.Users u
    ON u.UserId = ur.UserId
WHERE u.Email IN
(
    'hr.manager.demo@example.invalid',
    'payroll.manager.demo@example.invalid',
    'employee1.demo@example.invalid',
    'employee2.demo@example.invalid',
    'employee3.demo@example.invalid'
);

DELETE FROM hr.Employees
WHERE CompanyId = @SeedCompanyId;

DELETE FROM hr.Positions
WHERE CompanyId = @SeedCompanyId;

DELETE FROM hr.Departments
WHERE CompanyId = @SeedCompanyId;

DELETE FROM config.PayrollSettings
WHERE CompanyId = @SeedCompanyId;

DELETE FROM core.Branches
WHERE CompanyId = @SeedCompanyId;

DELETE FROM core.Companies
WHERE CompanyId = @SeedCompanyId;

DELETE FROM security.Users
WHERE Email IN
(
    'hr.manager.demo@example.invalid',
    'payroll.manager.demo@example.invalid',
    'employee1.demo@example.invalid',
    'employee2.demo@example.invalid',
    'employee3.demo@example.invalid'
);

DELETE tb
FROM config.TaxBrackets tb
INNER JOIN config.TaxRules tr
    ON tr.TaxRuleId = tb.TaxRuleId
WHERE tr.TaxName = 'Jamaica Personal Income Tax 2026';

DELETE tc
FROM config.TaxRuleComponents tc
INNER JOIN config.TaxRules tr
    ON tr.TaxRuleId = tc.TaxRuleId
WHERE tr.TaxName = 'Jamaica Personal Income Tax 2026';

DELETE FROM config.TaxRules
WHERE TaxName = 'Jamaica Personal Income Tax 2026';
