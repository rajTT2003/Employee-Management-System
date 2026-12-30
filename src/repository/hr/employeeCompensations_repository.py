from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.EmployeeCompensations import EmployeeCompensations
from src.repository.generic_repository import GenericRepository

class EmployeeCompensationsRepository(GenericRepository[EmployeeCompensations, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_compensations(row) -> EmployeeCompensations:
        return EmployeeCompensations(
            compensation_id=row[0],
            employee_id=row[1],
            pay_type=row[2],
            base_rate=row[3],
            pay_frequency_id=row[4],
            currency_code=row[5],
            effective_from=row[6],
            effective_to=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: EmployeeCompensations) -> int:
        sql = """
            INSERT INTO hr.EmployeeCompensations
            (
                EmployeeId,
                PayType,
                BaseRate,
                PayFrequencyId,
                CurrencyCode,
                EffectiveFrom,
                EffectiveTo
            )
            OUTPUT INSERTED.CompensationId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.pay_type,
                    record.base_rate,
                    record.pay_frequency_id,
                    record.currency_code,
                    record.effective_from,
                    record.effective_to
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeCompensations creation did not return an ID.")
            return result[0]

    def get_by_id(self, compensation_id: int) -> Optional[EmployeeCompensations]:
        sql = """
            SELECT
                CompensationId,
                EmployeeId,
                PayType,
                BaseRate,
                PayFrequencyId,
                CurrencyCode,
                EffectiveFrom,
                EffectiveTo,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeCompensations
            WHERE CompensationId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (compensation_id,))
            row = cursor.fetchone()
            return self._map_employee_compensations(row) if row else None

    def get_all(self) -> List[EmployeeCompensations]:
        sql = """
            SELECT
                CompensationId,
                EmployeeId,
                PayType,
                BaseRate,
                PayFrequencyId,
                CurrencyCode,
                EffectiveFrom,
                EffectiveTo,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeCompensations
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_compensations(row) for row in cursor.fetchall()]

    def get_history_for_employee(self, employee_id: int) -> List[EmployeeCompensations]:
        sql = """
            SELECT
                CompensationId,
                EmployeeId,
                PayType,
                BaseRate,
                PayFrequencyId,
                CurrencyCode,
                EffectiveFrom,
                EffectiveTo,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeCompensations
            WHERE EmployeeId = ?
            ORDER BY EffectiveFrom DESC, CompensationId DESC
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_id,))
            return [self._map_employee_compensations(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeCompensations) -> bool:
        if record.compensation_id is None:
            raise ValueError("Cannot update EmployeeCompensations without CompensationId.")

        sql = """
            UPDATE hr.EmployeeCompensations
            SET
                EmployeeId = ?,
                PayType = ?,
                BaseRate = ?,
                PayFrequencyId = ?,
                CurrencyCode = ?,
                EffectiveFrom = ?,
                EffectiveTo = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE CompensationId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.pay_type,
                    record.base_rate,
                    record.pay_frequency_id,
                    record.currency_code,
                    record.effective_from,
                    record.effective_to,
                    record.compensation_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, compensation_id: int) -> bool:
        sql = """
            DELETE FROM hr.EmployeeCompensations
            WHERE CompensationId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (compensation_id,))
            return cursor.rowcount > 0
