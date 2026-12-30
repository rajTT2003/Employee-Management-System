from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipEarnings import PayslipEarnings
from src.repository.generic_repository import GenericRepository

class PayslipEarningsRepository(GenericRepository[PayslipEarnings, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_earnings(row) -> PayslipEarnings:
        return PayslipEarnings(
            slip_earning_id=row[0],
            payslip_id=row[1],
            earning_type_id=row[2],
            description=row[3],
            quantity=row[4],
            rate_applied=row[5],
            amount_earned=row[6],
            is_taxable=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: PayslipEarnings) -> int:
        sql = """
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
            OUTPUT INSERTED.SlipEarningId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.earning_type_id,
                    record.description,
                    record.quantity,
                    record.rate_applied,
                    record.amount_earned,
                    record.is_taxable
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipEarnings creation did not return an ID.")
            return result[0]

    def get_by_id(self, slip_earning_id: int) -> Optional[PayslipEarnings]:
        sql = """
            SELECT
                SlipEarningId,
                PayslipId,
                EarningTypeId,
                Description,
                Quantity,
                RateApplied,
                AmountEarned,
                IsTaxable,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipEarnings
            WHERE SlipEarningId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (slip_earning_id,))
            row = cursor.fetchone()
            return self._map_payslip_earnings(row) if row else None

    def get_all(self) -> List[PayslipEarnings]:
        sql = """
            SELECT
                SlipEarningId,
                PayslipId,
                EarningTypeId,
                Description,
                Quantity,
                RateApplied,
                AmountEarned,
                IsTaxable,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipEarnings
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_earnings(row) for row in cursor.fetchall()]

    def update(self, record: PayslipEarnings) -> bool:
        if record.slip_earning_id is None:
            raise ValueError("Cannot update PayslipEarnings without SlipEarningId.")

        sql = """
            UPDATE payroll.PayslipEarnings
            SET
                PayslipId = ?,
                EarningTypeId = ?,
                Description = ?,
                Quantity = ?,
                RateApplied = ?,
                AmountEarned = ?,
                IsTaxable = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE SlipEarningId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.earning_type_id,
                    record.description,
                    record.quantity,
                    record.rate_applied,
                    record.amount_earned,
                    record.is_taxable,
                    record.slip_earning_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, slip_earning_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipEarnings
            WHERE SlipEarningId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (slip_earning_id,))
            return cursor.rowcount > 0
