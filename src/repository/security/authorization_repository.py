from typing import Any

from src.database.database import Database


class AuthorizationRepository:
    def __init__(self, database: Database):
        self._database = database

    def _fetch_all(self, sql: str, parameters: tuple[Any, ...]) -> list[tuple]:
        with self._database.connection() as connection:
            cursor = connection.cursor()
            try:
                cursor.execute(sql, parameters)
                return cursor.fetchall()
            finally:
                cursor.close()

    def get_company_memberships(self, user_id: int) -> list[tuple]:
        return self._fetch_all(
            """
            SELECT
                cu.CompanyUserId,
                cu.CompanyId,
                c.CompanyName,
                cu.EmployeeId,
                cu.IsActive
            FROM security.CompanyUsers cu
            INNER JOIN core.Companies c ON c.CompanyId = cu.CompanyId
            WHERE cu.UserId = ?
            ORDER BY c.CompanyName
            """,
            (user_id,)
        )

    def get_user_roles(self, user_id: int) -> list[str]:
        rows = self._fetch_all(
            """
            SELECT r.RoleName
            FROM security.UserRoles ur
            INNER JOIN security.Roles r ON r.RoleId = ur.RoleId
            WHERE ur.UserId = ?
            ORDER BY r.RoleName
            """,
            (user_id,)
        )
        return [row[0] for row in rows]

    def get_user_permissions(self, user_id: int) -> list[str]:
        rows = self._fetch_all(
            """
            SELECT DISTINCT p.PermissionName
            FROM security.UserRoles ur
            INNER JOIN security.RolePermissions rp
                ON rp.RoleId = ur.RoleId
            INNER JOIN security.Permissions p
                ON p.PermissionId = rp.PermissionId
            WHERE ur.UserId = ?
            ORDER BY p.PermissionName
            """,
            (user_id,)
        )
        return [row[0] for row in rows]

    def is_system_administrator(self, user_id: int) -> bool:
        rows = self._fetch_all(
            """
            SELECT 1
            FROM security.UserRoles ur
            INNER JOIN security.Roles r ON r.RoleId = ur.RoleId
            WHERE ur.UserId = ?
              AND r.RoleName = 'Administrator'
            """,
            (user_id,)
        )
        return bool(rows)

    def is_company_member(self, user_id: int, company_id: int) -> bool:
        rows = self._fetch_all(
            """
            SELECT 1
            FROM security.CompanyUsers
            WHERE UserId = ?
              AND CompanyId = ?
              AND IsActive = 1
            """,
            (user_id, company_id)
        )
        return bool(rows)
