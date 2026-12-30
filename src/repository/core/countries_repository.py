from typing import Any, List, Optional

from src.database.database import Database
from src.models.core.Countries import Countries
from src.repository.generic_repository import GenericRepository

class CountriesRepository(GenericRepository[Countries, str]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_countries(row) -> Countries:
        return Countries(
            country_code=row[0],
            country_name=row[1],
            currency_code=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: Countries) -> str:
        sql = """
            INSERT INTO core.Countries
            (
                CountryCode,
                CountryName,
                CurrencyCode
            )
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.country_name,
                    record.currency_code
                )
            )
            return record.country_code

    def get_by_id(self, country_code: str) -> Optional[Countries]:
        sql = """
            SELECT
                CountryCode,
                CountryName,
                CurrencyCode,
                CreatedAt,
                UpdatedAt
            FROM core.Countries
            WHERE CountryCode = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (country_code,))
            row = cursor.fetchone()
            return self._map_countries(row) if row else None

    def get_all(self) -> List[Countries]:
        sql = """
            SELECT
                CountryCode,
                CountryName,
                CurrencyCode,
                CreatedAt,
                UpdatedAt
            FROM core.Countries
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_countries(row) for row in cursor.fetchall()]

    def update(self, record: Countries) -> bool:
        sql = """
            UPDATE core.Countries
            SET
                CountryCode = ?,
                CountryName = ?,
                CurrencyCode = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE CountryCode = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.country_name,
                    record.currency_code,
                    record.country_code
                )
            )
            return cursor.rowcount > 0

    def delete(self, country_code: str) -> bool:
        sql = """
            DELETE FROM core.Countries
            WHERE CountryCode = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (country_code,))
            return cursor.rowcount > 0
