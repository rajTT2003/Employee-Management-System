from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.RolePermissions import RolePermissions
from src.repository.generic_repository import GenericRepository

class RolePermissionsRepository(GenericRepository[RolePermissions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_role_permissions(row) -> RolePermissions:
        return RolePermissions(
            role_permission_id=row[0],
            role_id=row[1],
            permission_id=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: RolePermissions) -> int:
        sql = """
            INSERT INTO security.RolePermissions
            (
                RoleId,
                PermissionId
            )
            OUTPUT INSERTED.RolePermissionId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.role_id,
                    record.permission_id
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("RolePermissions creation did not return an ID.")
            return result[0]

    def get_by_id(self, role_permission_id: int) -> Optional[RolePermissions]:
        sql = """
            SELECT
                RolePermissionId,
                RoleId,
                PermissionId,
                CreatedAt,
                UpdatedAt
            FROM security.RolePermissions
            WHERE RolePermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (role_permission_id,))
            row = cursor.fetchone()
            return self._map_role_permissions(row) if row else None

    def get_all(self) -> List[RolePermissions]:
        sql = """
            SELECT
                RolePermissionId,
                RoleId,
                PermissionId,
                CreatedAt,
                UpdatedAt
            FROM security.RolePermissions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_role_permissions(row) for row in cursor.fetchall()]

    def update(self, record: RolePermissions) -> bool:
        if record.role_permission_id is None:
            raise ValueError("Cannot update RolePermissions without RolePermissionId.")

        sql = """
            UPDATE security.RolePermissions
            SET
                RoleId = ?,
                PermissionId = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE RolePermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.role_id,
                    record.permission_id,
                    record.role_permission_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, role_permission_id: int) -> bool:
        sql = """
            DELETE FROM security.RolePermissions
            WHERE RolePermissionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (role_permission_id,))
            return cursor.rowcount > 0
