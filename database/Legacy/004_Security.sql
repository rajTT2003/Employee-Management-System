
-- =======================================================
-- 5. SECURITY SCHEMA
-- Authentication and authorization
-- =======================================================

-- -------------------------------------------------------
-- Users
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Roles
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Permissions
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- User Roles
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Role Permissions
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Company Users
-- -------------------------------------------------------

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

-- -------------------------------------------------------
-- Refresh Tokens
-- -------------------------------------------------------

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
