from typing import Any, List, Optional

from src.database.database import Database
from src.models.core.Companies import Companies
from src.repository.generic_repository import GenericRepository

class CompaniesRepository(GenericRepository[Companies, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_companies(row) -> Companies:
        return Companies(
            company_id=row[0],
            company_name=row[1],
            registration_number=row[2],
            currency_code=row[3],
            created_at=row[4],
            updated_at=row[5]
        )

    def create(self, record: Companies) -> int:
        sql = """
            INSERT INTO core.Companies
            (
                CompanyName,
                RegistrationNumber,
                CurrencyCode
            )
            OUTPUT INSERTED.CompanyId
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_name,
                    record.registration_number,
                    record.currency_code
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Companies creation did not return an ID.")
            return result[0]

    def get_by_id(self, company_id: int) -> Optional[Companies]:
        sql = """
            SELECT
                CompanyId,
                CompanyName,
                RegistrationNumber,
                CurrencyCode,
                CreatedAt,
                UpdatedAt
            FROM core.Companies
            WHERE CompanyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (company_id,))
            row = cursor.fetchone()
            return self._map_companies(row) if row else None

    def get_all(self) -> List[Companies]:
        sql = """
            SELECT
                CompanyId,
                CompanyName,
                RegistrationNumber,
                CurrencyCode,
                CreatedAt,
                UpdatedAt
            FROM core.Companies
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_companies(row) for row in cursor.fetchall()]

    def update(self, record: Companies) -> bool:
        if record.company_id is None:
            raise ValueError("Cannot update Companies without CompanyId.")

        sql = """
            UPDATE core.Companies
            SET
                CompanyName = ?,
                RegistrationNumber = ?,
                CurrencyCode = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE CompanyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_name,
                    record.registration_number,
                    record.currency_code,
                    record.company_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, company_id: int) -> bool:
        sql = """
            DELETE FROM core.Companies
            WHERE CompanyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (company_id,))
            return cursor.rowcount > 0
