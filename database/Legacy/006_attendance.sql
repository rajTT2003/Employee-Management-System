-- =======================================================
-- 7. ATTENDANCE SCHEMA
-- Time, attendance and leave management
-- =======================================================

-- -------------------------------------------------------
-- Attendance Records
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Timesheets
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Leave Types
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Employee Leaves
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Public Holidays
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Work Schedules
-- -------------------------------------------------------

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
