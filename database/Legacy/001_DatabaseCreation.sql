-- UP
/*
===========================================================
    PAYROLL MANAGEMENT SYSTEM
    Database: PayrollDB
    DBMS: Microsoft SQL Server
    Version: Initial Database Schema
===========================================================
*/

-- =======================================================
-- 1. DATABASE CREATION
-- =======================================================

IF DB_ID('EmployeeManagementDB') IS NULL
BEGIN
    CREATE DATABASE EmployeeManagementDB;
END;
GO

USE EmployeeManagementDB;
GO

-- =======================================================
-- 2. SCHEMA CREATION
-- =======================================================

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


-- DOWN