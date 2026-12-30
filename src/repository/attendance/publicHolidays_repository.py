from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.PublicHolidays import PublicHolidays
from src.repository.generic_repository import GenericRepository

class PublicHolidaysRepository(GenericRepository[PublicHolidays, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_public_holidays(row) -> PublicHolidays:
        return PublicHolidays(
            holiday_id=row[0],
            country_code=row[1],
            holiday_date=row[2],
            holiday_name=row[3],
            created_at=row[4],
            updated_at=row[5]
        )

    def create(self, record: PublicHolidays) -> int:
        sql = """
            INSERT INTO attendance.PublicHolidays
            (
                CountryCode,
                HolidayDate,
                HolidayName
            )
            OUTPUT INSERTED.HolidayId
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.holiday_date,
                    record.holiday_name
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PublicHolidays creation did not return an ID.")
            return result[0]

    def get_by_id(self, holiday_id: int) -> Optional[PublicHolidays]:
        sql = """
            SELECT
                HolidayId,
                CountryCode,
                HolidayDate,
                HolidayName,
                CreatedAt,
                UpdatedAt
            FROM attendance.PublicHolidays
            WHERE HolidayId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (holiday_id,))
            row = cursor.fetchone()
            return self._map_public_holidays(row) if row else None

    def get_all(self) -> List[PublicHolidays]:
        sql = """
            SELECT
                HolidayId,
                CountryCode,
                HolidayDate,
                HolidayName,
                CreatedAt,
                UpdatedAt
            FROM attendance.PublicHolidays
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_public_holidays(row) for row in cursor.fetchall()]

    def update(self, record: PublicHolidays) -> bool:
        if record.holiday_id is None:
            raise ValueError("Cannot update PublicHolidays without HolidayId.")

        sql = """
            UPDATE attendance.PublicHolidays
            SET
                CountryCode = ?,
                HolidayDate = ?,
                HolidayName = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE HolidayId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.holiday_date,
                    record.holiday_name,
                    record.holiday_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, holiday_id: int) -> bool:
        sql = """
            DELETE FROM attendance.PublicHolidays
            WHERE HolidayId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (holiday_id,))
            return cursor.rowcount > 0
