from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipAdjustments import PayslipAdjustments
from src.repository.generic_repository import GenericRepository

class PayslipAdjustmentsRepository(GenericRepository[PayslipAdjustments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_adjustments(row) -> PayslipAdjustments:
        return PayslipAdjustments(
            adjustment_id=row[0],
            payslip_id=row[1],
            adjustment_type=row[2],
            amount=row[3],
            reason=row[4],
            created_at=row[5],
            created_by=row[6],
            updated_at=row[7]
        )

    def create(self, record: PayslipAdjustments) -> int:
        sql = """
            INSERT INTO payroll.PayslipAdjustments
            (
                PayslipId,
                AdjustmentType,
                Amount,
                Reason,
                CreatedBy
            )
            OUTPUT INSERTED.AdjustmentId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.adjustment_type,
                    record.amount,
                    record.reason,
                    record.created_by
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipAdjustments creation did not return an ID.")
            return result[0]

    def get_by_id(self, adjustment_id: int) -> Optional[PayslipAdjustments]:
        sql = """
            SELECT
                AdjustmentId,
                PayslipId,
                AdjustmentType,
                Amount,
                Reason,
                CreatedAt,
                CreatedBy,
                UpdatedAt
            FROM payroll.PayslipAdjustments
            WHERE AdjustmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (adjustment_id,))
            row = cursor.fetchone()
            return self._map_payslip_adjustments(row) if row else None

    def get_all(self) -> List[PayslipAdjustments]:
        sql = """
            SELECT
                AdjustmentId,
                PayslipId,
                AdjustmentType,
                Amount,
                Reason,
                CreatedAt,
                CreatedBy,
                UpdatedAt
            FROM payroll.PayslipAdjustments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_adjustments(row) for row in cursor.fetchall()]

    def update(self, record: PayslipAdjustments) -> bool:
        if record.adjustment_id is None:
            raise ValueError("Cannot update PayslipAdjustments without AdjustmentId.")

        sql = """
            UPDATE payroll.PayslipAdjustments
            SET
                PayslipId = ?,
                AdjustmentType = ?,
                Amount = ?,
                Reason = ?,
                CreatedBy = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE AdjustmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.adjustment_type,
                    record.amount,
                    record.reason,
                    record.created_by,
                    record.adjustment_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, adjustment_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipAdjustments
            WHERE AdjustmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (adjustment_id,))
            return cursor.rowcount > 0
