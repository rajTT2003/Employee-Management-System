from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.Permissions import Permissions
from src.repository.generic_repository import GenericRepository

class PermissionsRepository(GenericRepository[Permissions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_permissions(row) -> Permissions:
        return Permissions(
            permission_id=row[0],
            permission_name=row[1],
            description=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: Permissions) -> int:
        sql = """
            INSERT INTO security.Permissions
            (
                PermissionName,
                Description
            )
            OUTPUT INSERTED.PermissionId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.permission_name,
                    record.description
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Permissions creation did not return an ID.")
            return result[0]

    def get_by_id(self, permission_id: int) -> Optional[Permissions]:
        sql = """
            SELECT
                PermissionId,
                PermissionName,
                Description,
                CreatedAt,
                UpdatedAt
            FROM security.Permissions
            WHERE PermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (permission_id,))
            row = cursor.fetchone()
            return self._map_permissions(row) if row else None

    def get_all(self) -> List[Permissions]:
        sql = """
            SELECT
                PermissionId,
                PermissionName,
                Description,
                CreatedAt,
                UpdatedAt
            FROM security.Permissions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_permissions(row) for row in cursor.fetchall()]

    def update(self, record: Permissions) -> bool:
        if record.permission_id is None:
            raise ValueError("Cannot update Permissions without PermissionId.")

        sql = """
            UPDATE security.Permissions
            SET
                PermissionName = ?,
                Description = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.permission_name,
                    record.description,
                    record.permission_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, permission_id: int) -> bool:
        sql = """
            DELETE FROM security.Permissions
            WHERE PermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (permission_id,))
            return cursor.rowcount > 0
