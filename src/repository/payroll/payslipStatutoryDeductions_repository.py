from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipStatutoryDeductions import PayslipStatutoryDeductions
from src.repository.generic_repository import GenericRepository

class PayslipStatutoryDeductionsRepository(GenericRepository[PayslipStatutoryDeductions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_statutory_deductions(row) -> PayslipStatutoryDeductions:
        return PayslipStatutoryDeductions(
            statutory_deduction_id=row[0],
            payslip_id=row[1],
            component_id=row[2],
            description=row[3],
            taxable_basis=row[4],
            rate_applied=row[5],
            amount_deducted=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: PayslipStatutoryDeductions) -> int:
        sql = """
            INSERT INTO payroll.PayslipStatutoryDeductions
            (
                PayslipId,
                ComponentId,
                Description,
                TaxableBasis,
                RateApplied,
                AmountDeducted
            )
            OUTPUT INSERTED.StatutoryDeductionId
            VALUES (?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.component_id,
                    record.description,
                    record.taxable_basis,
                    record.rate_applied,
                    record.amount_deducted
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipStatutoryDeductions creation did not return an ID.")
            return result[0]

    def get_by_id(self, statutory_deduction_id: int) -> Optional[PayslipStatutoryDeductions]:
        sql = """
            SELECT
                StatutoryDeductionId,
                PayslipId,
                ComponentId,
                Description,
                TaxableBasis,
                RateApplied,
                AmountDeducted,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipStatutoryDeductions
            WHERE StatutoryDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (statutory_deduction_id,))
            row = cursor.fetchone()
            return self._map_payslip_statutory_deductions(row) if row else None

    def get_all(self) -> List[PayslipStatutoryDeductions]:
        sql = """
            SELECT
                StatutoryDeductionId,
                PayslipId,
                ComponentId,
                Description,
                TaxableBasis,
                RateApplied,
                AmountDeducted,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipStatutoryDeductions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_statutory_deductions(row) for row in cursor.fetchall()]

    def update(self, record: PayslipStatutoryDeductions) -> bool:
        if record.statutory_deduction_id is None:
            raise ValueError("Cannot update PayslipStatutoryDeductions without StatutoryDeductionId.")

        sql = """
            UPDATE payroll.PayslipStatutoryDeductions
            SET
                PayslipId = ?,
                ComponentId = ?,
                Description = ?,
                TaxableBasis = ?,
                RateApplied = ?,
                AmountDeducted = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE StatutoryDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.component_id,
                    record.description,
                    record.taxable_basis,
                    record.rate_applied,
                    record.amount_deducted,
                    record.statutory_deduction_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, statutory_deduction_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipStatutoryDeductions
            WHERE StatutoryDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (statutory_deduction_id,))
            return cursor.rowcount > 0
