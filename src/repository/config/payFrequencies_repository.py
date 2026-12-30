from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.PayFrequencies import PayFrequencies
from src.repository.generic_repository import GenericRepository

class PayFrequenciesRepository(GenericRepository[PayFrequencies, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_pay_frequencies(row) -> PayFrequencies:
        return PayFrequencies(
            pay_frequency_id=row[0],
            frequency_name=row[1],
            periods_per_year=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: PayFrequencies) -> int:
        sql = """
            INSERT INTO config.PayFrequencies
            (
                FrequencyName,
                PeriodsPerYear
            )
            OUTPUT INSERTED.PayFrequencyId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.frequency_name,
                    record.periods_per_year
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayFrequencies creation did not return an ID.")
            return result[0]

    def get_by_id(self, pay_frequency_id: int) -> Optional[PayFrequencies]:
        sql = """
            SELECT
                PayFrequencyId,
                FrequencyName,
                PeriodsPerYear,
                CreatedAt,
                UpdatedAt
            FROM config.PayFrequencies
            WHERE PayFrequencyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (pay_frequency_id,))
            row = cursor.fetchone()
            return self._map_pay_frequencies(row) if row else None

    def get_all(self) -> List[PayFrequencies]:
        sql = """
            SELECT
                PayFrequencyId,
                FrequencyName,
                PeriodsPerYear,
                CreatedAt,
                UpdatedAt
            FROM config.PayFrequencies
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_pay_frequencies(row) for row in cursor.fetchall()]

    def update(self, record: PayFrequencies) -> bool:
        if record.pay_frequency_id is None:
            raise ValueError("Cannot update PayFrequencies without PayFrequencyId.")

        sql = """
            UPDATE config.PayFrequencies
            SET
                FrequencyName = ?,
                PeriodsPerYear = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PayFrequencyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.frequency_name,
                    record.periods_per_year,
                    record.pay_frequency_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, pay_frequency_id: int) -> bool:
        sql = """
            DELETE FROM config.PayFrequencies
            WHERE PayFrequencyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (pay_frequency_id,))
            return cursor.rowcount > 0
