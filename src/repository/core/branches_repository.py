from typing import Any, List, Optional

from src.database.database import Database
from src.models.core.Branches import Branches
from src.repository.generic_repository import GenericRepository

class BranchesRepository(GenericRepository[Branches, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_branches(row) -> Branches:
        return Branches(
            branch_id=row[0],
            company_id=row[1],
            address_id=row[2],
            branch_name=row[3],
            is_active=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: Branches) -> int:
        sql = """
            INSERT INTO core.Branches
            (
                CompanyId,
                AddressId,
                BranchName,
                IsActive
            )
            OUTPUT INSERTED.BranchId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.address_id,
                    record.branch_name,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Branches creation did not return an ID.")
            return result[0]

    def get_by_id(self, branch_id: int) -> Optional[Branches]:
        sql = """
            SELECT
                BranchId,
                CompanyId,
                AddressId,
                BranchName,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM core.Branches
            WHERE BranchId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (branch_id,))
            row = cursor.fetchone()
            return self._map_branches(row) if row else None

    def get_all(self) -> List[Branches]:
        sql = """
            SELECT
                BranchId,
                CompanyId,
                AddressId,
                BranchName,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM core.Branches
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_branches(row) for row in cursor.fetchall()]

    def update(self, record: Branches) -> bool:
        if record.branch_id is None:
            raise ValueError("Cannot update Branches without BranchId.")

        sql = """
            UPDATE core.Branches
            SET
                CompanyId = ?,
                AddressId = ?,
                BranchName = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE BranchId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.address_id,
                    record.branch_name,
                    record.is_active,
                    record.branch_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, branch_id: int) -> bool:
        sql = """
            DELETE FROM core.Branches
            WHERE BranchId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (branch_id,))
            return cursor.rowcount > 0
