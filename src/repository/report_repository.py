from datetime import date
from typing import Any, Iterable

from src.database.database import Database


class ReportRepository:
    def __init__(self, database: Database):
        self._database = database

    def _fetch_all(self, sql: str, parameters: tuple[Any, ...] = ()) -> list[tuple]:
        with self._database.connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute(sql, parameters)
                return cursor.fetchall()
            finally:
                cursor.close()

    def employee_roster(self, company_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                e.EmploymentStatus,
                e.HireDate,
                e.TerminationDate,
                d.DepartmentName,
                p.PositionName,
                b.BranchName
            FROM hr.Employees e
            LEFT JOIN hr.EmployeeAssignments ea
                ON ea.EmployeeId = e.EmployeeId
               AND ea.IsPrimary = 1
               AND ea.EffectiveFrom <= CAST(GETUTCDATE() AS DATE)
               AND (ea.EffectiveTo IS NULL OR ea.EffectiveTo >= CAST(GETUTCDATE() AS DATE))
            LEFT JOIN hr.Departments d ON d.DepartmentId = ea.DepartmentId
            LEFT JOIN hr.Positions p ON p.PositionId = ea.PositionId
            LEFT JOIN core.Branches b ON b.BranchId = ea.BranchId
            WHERE e.CompanyId = ?
            ORDER BY e.LastName, e.FirstName
            """,
            (company_id,)
        )

    def attendance_summary(self, company_id: int, start_date: date, end_date: date) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                ar.AttendanceStatus,
                COUNT(*) AS RecordCount
            FROM attendance.AttendanceRecords ar
            INNER JOIN hr.Employees e ON e.EmployeeId = ar.EmployeeId
            WHERE e.CompanyId = ?
              AND ar.AttendanceDate BETWEEN ? AND ?
            GROUP BY
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                ar.AttendanceStatus
            ORDER BY e.LastName, e.FirstName, ar.AttendanceStatus
            """,
            (company_id, start_date, end_date)
        )

    def leave_usage(self, company_id: int, start_date: date, end_date: date) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                lt.LeaveName,
                el.Status,
                SUM(DATEDIFF(DAY, el.StartDate, el.EndDate) + 1) AS LeaveDays
            FROM attendance.EmployeeLeaves el
            INNER JOIN hr.Employees e ON e.EmployeeId = el.EmployeeId
            INNER JOIN attendance.LeaveTypes lt ON lt.LeaveTypeId = el.LeaveTypeId
            WHERE e.CompanyId = ?
              AND el.StartDate <= ?
              AND el.EndDate >= ?
            GROUP BY
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                lt.LeaveName,
                el.Status
            ORDER BY e.LastName, e.FirstName, lt.LeaveName
            """,
            (company_id, end_date, start_date)
        )

    def payroll_register(self, company_id: int, period_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                p.GrossPay,
                p.TotalDeductions,
                p.NetPay,
                p.Status
            FROM payroll.Payslips p
            INNER JOIN hr.Employees e ON e.EmployeeId = p.EmployeeId
            INNER JOIN payroll.PayrollRuns r ON r.PayrollRunId = p.PayrollRunId
            WHERE r.CompanyId = ?
              AND r.PeriodId = ?
            ORDER BY e.LastName, e.FirstName
            """,
            (company_id, period_id)
        )

    def payroll_period_totals(self, company_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                pp.PeriodId,
                pp.PeriodStart,
                pp.PeriodEnd,
                pp.PaymentDate,
                pp.Status,
                SUM(p.GrossPay) AS GrossPay,
                SUM(p.TotalDeductions) AS TotalDeductions,
                SUM(p.NetPay) AS NetPay
            FROM payroll.PayrollPeriods pp
            LEFT JOIN payroll.PayrollRuns r ON r.PeriodId = pp.PeriodId
            LEFT JOIN payroll.Payslips p ON p.PayrollRunId = r.PayrollRunId
            WHERE pp.CompanyId = ?
            GROUP BY
                pp.PeriodId,
                pp.PeriodStart,
                pp.PeriodEnd,
                pp.PaymentDate,
                pp.Status
            ORDER BY pp.PeriodStart DESC
            """,
            (company_id,)
        )

    def statutory_deduction_summary(self, company_id: int, period_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                tr.TaxName,
                trc.ComponentName,
                SUM(psd.AmountDeducted) AS AmountDeducted
            FROM payroll.PayslipStatutoryDeductions psd
            INNER JOIN config.TaxRuleComponents trc
                ON trc.ComponentId = psd.ComponentId
            INNER JOIN config.TaxRules tr
                ON tr.TaxRuleId = trc.TaxRuleId
            INNER JOIN payroll.Payslips p ON p.PayslipId = psd.PayslipId
            INNER JOIN payroll.PayrollRuns r ON r.PayrollRunId = p.PayrollRunId
            WHERE r.CompanyId = ?
              AND r.PeriodId = ?
            GROUP BY tr.TaxName, trc.ComponentName
            ORDER BY tr.TaxName, trc.ComponentName
            """,
            (company_id, period_id)
        )

    def payment_status(self, company_id: int, period_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                e.EmployeeNumber,
                e.FirstName,
                e.LastName,
                pp.Amount,
                pp.PaymentMethod,
                pp.PaymentReference,
                pp.PaymentDate,
                pp.Status
            FROM payroll.PayslipPayments pp
            INNER JOIN payroll.Payslips p ON p.PayslipId = pp.PayslipId
            INNER JOIN payroll.PayrollRuns r ON r.PayrollRunId = p.PayrollRunId
            INNER JOIN hr.Employees e ON e.EmployeeId = p.EmployeeId
            WHERE r.CompanyId = ?
              AND r.PeriodId = ?
            ORDER BY pp.PaymentDate DESC, e.LastName, e.FirstName
            """,
            (company_id, period_id)
        )

    def headcount(self, company_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                EmploymentStatus,
                COUNT(*) AS EmployeeCount
            FROM hr.Employees
            WHERE CompanyId = ?
            GROUP BY EmploymentStatus
            ORDER BY EmploymentStatus
            """,
            (company_id,)
        )
