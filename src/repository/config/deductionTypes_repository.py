from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.DeductionTypes import DeductionTypes
from src.repository.generic_repository import GenericRepository

class DeductionTypesRepository(GenericRepository[DeductionTypes, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_deduction_types(row) -> DeductionTypes:
        return DeductionTypes(
            deduction_type_id=row[0],
            company_id=row[1],
            deduction_name=row[2],
            calculation_type=row[3],
            is_pre_tax=row[4],
            is_active=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: DeductionTypes) -> int:
        sql = """
            INSERT INTO config.DeductionTypes
            (
                CompanyId,
                DeductionName,
                CalculationType,
                IsPreTax,
                IsActive
            )
            OUTPUT INSERTED.DeductionTypeId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.deduction_name,
                    record.calculation_type,
                    record.is_pre_tax,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("DeductionTypes creation did not return an ID.")
            return result[0]

    def get_by_id(self, deduction_type_id: int) -> Optional[DeductionTypes]:
        sql = """
            SELECT
                DeductionTypeId,
                CompanyId,
                DeductionName,
                CalculationType,
                IsPreTax,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.DeductionTypes
            WHERE DeductionTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (deduction_type_id,))
            row = cursor.fetchone()
            return self._map_deduction_types(row) if row else None

    def get_all(self) -> List[DeductionTypes]:
        sql = """
            SELECT
                DeductionTypeId,
                CompanyId,
                DeductionName,
                CalculationType,
                IsPreTax,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.DeductionTypes
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_deduction_types(row) for row in cursor.fetchall()]

    def update(self, record: DeductionTypes) -> bool:
        if record.deduction_type_id is None:
            raise ValueError("Cannot update DeductionTypes without DeductionTypeId.")

        sql = """
            UPDATE config.DeductionTypes
            SET
                CompanyId = ?,
                DeductionName = ?,
                CalculationType = ?,
                IsPreTax = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE DeductionTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.deduction_name,
                    record.calculation_type,
                    record.is_pre_tax,
                    record.is_active,
                    record.deduction_type_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, deduction_type_id: int) -> bool:
        sql = """
            DELETE FROM config.DeductionTypes
            WHERE DeductionTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (deduction_type_id,))
            return cursor.rowcount > 0
