from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipDeductions import PayslipDeductions
from src.repository.generic_repository import GenericRepository

class PayslipDeductionsRepository(GenericRepository[PayslipDeductions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_deductions(row) -> PayslipDeductions:
        return PayslipDeductions(
            slip_deduction_id=row[0],
            payslip_id=row[1],
            employee_deduction_id=row[2],
            deduction_type_id=row[3],
            description=row[4],
            amount_deducted=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: PayslipDeductions) -> int:
        sql = """
            INSERT INTO payroll.PayslipDeductions
            (
                PayslipId,
                EmployeeDeductionId,
                DeductionTypeId,
                Description,
                AmountDeducted
            )
            OUTPUT INSERTED.SlipDeductionId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.employee_deduction_id,
                    record.deduction_type_id,
                    record.description,
                    record.amount_deducted
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipDeductions creation did not return an ID.")
            return result[0]

    def get_by_id(self, slip_deduction_id: int) -> Optional[PayslipDeductions]:
        sql = """
            SELECT
                SlipDeductionId,
                PayslipId,
                EmployeeDeductionId,
                DeductionTypeId,
                Description,
                AmountDeducted,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipDeductions
            WHERE SlipDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (slip_deduction_id,))
            row = cursor.fetchone()
            return self._map_payslip_deductions(row) if row else None

    def get_all(self) -> List[PayslipDeductions]:
        sql = """
            SELECT
                SlipDeductionId,
                PayslipId,
                EmployeeDeductionId,
                DeductionTypeId,
                Description,
                AmountDeducted,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipDeductions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_deductions(row) for row in cursor.fetchall()]

    def update(self, record: PayslipDeductions) -> bool:
        if record.slip_deduction_id is None:
            raise ValueError("Cannot update PayslipDeductions without SlipDeductionId.")

        sql = """
            UPDATE payroll.PayslipDeductions
            SET
                PayslipId = ?,
                EmployeeDeductionId = ?,
                DeductionTypeId = ?,
                Description = ?,
                AmountDeducted = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE SlipDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.employee_deduction_id,
                    record.deduction_type_id,
                    record.description,
                    record.amount_deducted,
                    record.slip_deduction_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, slip_deduction_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipDeductions
            WHERE SlipDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (slip_deduction_id,))
            return cursor.rowcount > 0
