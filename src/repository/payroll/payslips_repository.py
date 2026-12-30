from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.Payslips import Payslips
from src.repository.generic_repository import GenericRepository

class PayslipsRepository(GenericRepository[Payslips, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslips(row) -> Payslips:
        return Payslips(
            payslip_id=row[0],
            payroll_run_id=row[1],
            employee_id=row[2],
            currency_code=row[3],
            gross_pay=row[4],
            total_deductions=row[5],
            net_pay=row[6],
            taxable_income=row[7],
            status=row[8],
            calculated_at=row[9],
            created_at=row[10],
            updated_at=row[11]
        )

    def create(self, record: Payslips) -> int:
        sql = """
            INSERT INTO payroll.Payslips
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
            OUTPUT INSERTED.PayslipId
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payroll_run_id,
                    record.employee_id,
                    record.currency_code,
                    record.gross_pay,
                    record.total_deductions,
                    record.net_pay,
                    record.taxable_income,
                    record.status,
                    record.calculated_at
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Payslips creation did not return an ID.")
            return result[0]

    def get_by_id(self, payslip_id: int) -> Optional[Payslips]:
        sql = """
            SELECT
                PayslipId,
                PayrollRunId,
                EmployeeId,
                CurrencyCode,
                GrossPay,
                TotalDeductions,
                NetPay,
                TaxableIncome,
                Status,
                CalculatedAt,
                CreatedAt,
                UpdatedAt
            FROM payroll.Payslips
            WHERE PayslipId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payslip_id,))
            row = cursor.fetchone()
            return self._map_payslips(row) if row else None

    def get_all(self) -> List[Payslips]:
        sql = """
            SELECT
                PayslipId,
                PayrollRunId,
                EmployeeId,
                CurrencyCode,
                GrossPay,
                TotalDeductions,
                NetPay,
                TaxableIncome,
                Status,
                CalculatedAt,
                CreatedAt,
                UpdatedAt
            FROM payroll.Payslips
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslips(row) for row in cursor.fetchall()]

    def update(self, record: Payslips) -> bool:
        if record.payslip_id is None:
            raise ValueError("Cannot update Payslips without PayslipId.")

        sql = """
            UPDATE payroll.Payslips
            SET
                PayrollRunId = ?,
                EmployeeId = ?,
                CurrencyCode = ?,
                GrossPay = ?,
                TotalDeductions = ?,
                NetPay = ?,
                TaxableIncome = ?,
                Status = ?,
                CalculatedAt = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PayslipId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payroll_run_id,
                    record.employee_id,
                    record.currency_code,
                    record.gross_pay,
                    record.total_deductions,
                    record.net_pay,
                    record.taxable_income,
                    record.status,
                    record.calculated_at,
                    record.payslip_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, payslip_id: int) -> bool:
        sql = """
            DELETE FROM payroll.Payslips
            WHERE PayslipId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payslip_id,))
            return cursor.rowcount > 0
