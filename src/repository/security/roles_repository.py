from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.Roles import Roles
from src.repository.generic_repository import GenericRepository

class RolesRepository(GenericRepository[Roles, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_roles(row) -> Roles:
        return Roles(
            role_id=row[0],
            role_name=row[1],
            description=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: Roles) -> int:
        sql = """
            INSERT INTO security.Roles
            (
                RoleName,
                Description
            )
            OUTPUT INSERTED.RoleId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.role_name,
                    record.description
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Roles creation did not return an ID.")
            return result[0]

    def get_by_id(self, role_id: int) -> Optional[Roles]:
        sql = """
            SELECT
                RoleId,
                RoleName,
                Description,
                CreatedAt,
                UpdatedAt
            FROM security.Roles
            WHERE RoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (role_id,))
            row = cursor.fetchone()
            return self._map_roles(row) if row else None

    def get_all(self) -> List[Roles]:
        sql = """
            SELECT
                RoleId,
                RoleName,
                Description,
                CreatedAt,
                UpdatedAt
            FROM security.Roles
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_roles(row) for row in cursor.fetchall()]

    def update(self, record: Roles) -> bool:
        if record.role_id is None:
            raise ValueError("Cannot update Roles without RoleId.")

        sql = """
            UPDATE security.Roles
            SET
                RoleName = ?,
                Description = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE RoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.role_name,
                    record.description,
                    record.role_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, role_id: int) -> bool:
        sql = """
            DELETE FROM security.Roles
            WHERE RoleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (role_id,))
            return cursor.rowcount > 0
