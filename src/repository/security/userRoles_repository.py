from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.UserRoles import UserRoles
from src.repository.generic_repository import GenericRepository

class UserRolesRepository(GenericRepository[UserRoles, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_user_roles(row) -> UserRoles:
        return UserRoles(
            user_role_id=row[0],
            user_id=row[1],
            role_id=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: UserRoles) -> int:
        sql = """
            INSERT INTO security.UserRoles
            (
                UserId,
                RoleId
            )
            OUTPUT INSERTED.UserRoleId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.user_id,
                    record.role_id
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("UserRoles creation did not return an ID.")
            return result[0]

    def get_by_id(self, user_role_id: int) -> Optional[UserRoles]:
        sql = """
            SELECT
                UserRoleId,
                UserId,
                RoleId,
                CreatedAt,
                UpdatedAt
            FROM security.UserRoles
            WHERE UserRoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (user_role_id,))
            row = cursor.fetchone()
            return self._map_user_roles(row) if row else None

    def get_all(self) -> List[UserRoles]:
        sql = """
            SELECT
                UserRoleId,
                UserId,
                RoleId,
                CreatedAt,
                UpdatedAt
            FROM security.UserRoles
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_user_roles(row) for row in cursor.fetchall()]

    def update(self, record: UserRoles) -> bool:
        if record.user_role_id is None:
            raise ValueError("Cannot update UserRoles without UserRoleId.")

        sql = """
            UPDATE security.UserRoles
            SET
                UserId = ?,
                RoleId = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE UserRoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.user_id,
                    record.role_id,
                    record.user_role_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, user_role_id: int) -> bool:
        sql = """
            DELETE FROM security.UserRoles
            WHERE UserRoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (user_role_id,))
            return cursor.rowcount > 0
