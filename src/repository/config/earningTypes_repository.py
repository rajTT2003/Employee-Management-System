from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.EarningTypes import EarningTypes
from src.repository.generic_repository import GenericRepository

class EarningTypesRepository(GenericRepository[EarningTypes, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_earning_types(row) -> EarningTypes:
        return EarningTypes(
            earning_type_id=row[0],
            company_id=row[1],
            earning_name=row[2],
            rate_multiplier=row[3],
            is_taxable=row[4],
            is_active=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: EarningTypes) -> int:
        sql = """
            INSERT INTO config.EarningTypes
            (
                CompanyId,
                EarningName,
                RateMultiplier,
                IsTaxable,
                IsActive
            )
            OUTPUT INSERTED.EarningTypeId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.earning_name,
                    record.rate_multiplier,
                    record.is_taxable,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EarningTypes creation did not return an ID.")
            return result[0]

    def get_by_id(self, earning_type_id: int) -> Optional[EarningTypes]:
        sql = """
            SELECT
                EarningTypeId,
                CompanyId,
                EarningName,
                RateMultiplier,
                IsTaxable,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.EarningTypes
            WHERE EarningTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (earning_type_id,))
            row = cursor.fetchone()
            return self._map_earning_types(row) if row else None

    def get_all(self) -> List[EarningTypes]:
        sql = """
            SELECT
                EarningTypeId,
                CompanyId,
                EarningName,
                RateMultiplier,
                IsTaxable,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.EarningTypes
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_earning_types(row) for row in cursor.fetchall()]

    def update(self, record: EarningTypes) -> bool:
        if record.earning_type_id is None:
            raise ValueError("Cannot update EarningTypes without EarningTypeId.")

        sql = """
            UPDATE config.EarningTypes
            SET
                CompanyId = ?,
                EarningName = ?,
                RateMultiplier = ?,
                IsTaxable = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EarningTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.earning_name,
                    record.rate_multiplier,
                    record.is_taxable,
                    record.is_active,
                    record.earning_type_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, earning_type_id: int) -> bool:
        sql = """
            DELETE FROM config.EarningTypes
            WHERE EarningTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (earning_type_id,))
            return cursor.rowcount > 0
