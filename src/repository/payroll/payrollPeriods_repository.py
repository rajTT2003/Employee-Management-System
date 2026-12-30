from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayrollPeriods import PayrollPeriods
from src.repository.generic_repository import GenericRepository

class PayrollPeriodsRepository(GenericRepository[PayrollPeriods, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payroll_periods(row) -> PayrollPeriods:
        return PayrollPeriods(
            period_id=row[0],
            company_id=row[1],
            pay_frequency_id=row[2],
            period_start=row[3],
            period_end=row[4],
            payment_date=row[5],
            status=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: PayrollPeriods) -> int:
        sql = """
            INSERT INTO payroll.PayrollPeriods
            (
                CompanyId,
                PayFrequencyId,
                PeriodStart,
                PeriodEnd,
                PaymentDate,
                Status
            )
            OUTPUT INSERTED.PeriodId
            VALUES (?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.pay_frequency_id,
                    record.period_start,
                    record.period_end,
                    record.payment_date,
                    record.status
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayrollPeriods creation did not return an ID.")
            return result[0]

    def get_by_id(self, period_id: int) -> Optional[PayrollPeriods]:
        sql = """
            SELECT
                PeriodId,
                CompanyId,
                PayFrequencyId,
                PeriodStart,
                PeriodEnd,
                PaymentDate,
                Status,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayrollPeriods
            WHERE PeriodId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (period_id,))
            row = cursor.fetchone()
            return self._map_payroll_periods(row) if row else None

    def get_all(self) -> List[PayrollPeriods]:
        sql = """
            SELECT
                PeriodId,
                CompanyId,
                PayFrequencyId,
                PeriodStart,
                PeriodEnd,
                PaymentDate,
                Status,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayrollPeriods
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payroll_periods(row) for row in cursor.fetchall()]

    def update(self, record: PayrollPeriods) -> bool:
        if record.period_id is None:
            raise ValueError("Cannot update PayrollPeriods without PeriodId.")

        sql = """
            UPDATE payroll.PayrollPeriods
            SET
                CompanyId = ?,
                PayFrequencyId = ?,
                PeriodStart = ?,
                PeriodEnd = ?,
                PaymentDate = ?,
                Status = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PeriodId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.pay_frequency_id,
                    record.period_start,
                    record.period_end,
                    record.payment_date,
                    record.status,
                    record.period_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, period_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayrollPeriods
            WHERE PeriodId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (period_id,))
            return cursor.rowcount > 0
