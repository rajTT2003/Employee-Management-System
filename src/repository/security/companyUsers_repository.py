from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.CompanyUsers import CompanyUsers
from src.repository.generic_repository import GenericRepository

class CompanyUsersRepository(GenericRepository[CompanyUsers, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_company_users(row) -> CompanyUsers:
        return CompanyUsers(
            company_user_id=row[0],
            company_id=row[1],
            user_id=row[2],
            employee_id=row[3],
            is_active=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: CompanyUsers) -> int:
        sql = """
            INSERT INTO security.CompanyUsers
            (
                CompanyId,
                UserId,
                EmployeeId,
                IsActive
            )
            OUTPUT INSERTED.CompanyUserId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.user_id,
                    record.employee_id,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("CompanyUsers creation did not return an ID.")
            return result[0]

    def get_by_id(self, company_user_id: int) -> Optional[CompanyUsers]:
        sql = """
            SELECT
                CompanyUserId,
                CompanyId,
                UserId,
                EmployeeId,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM security.CompanyUsers
            WHERE CompanyUserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (company_user_id,))
            row = cursor.fetchone()
            return self._map_company_users(row) if row else None

    def get_all(self) -> List[CompanyUsers]:
        sql = """
            SELECT
                CompanyUserId,
                CompanyId,
                UserId,
                EmployeeId,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM security.CompanyUsers
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_company_users(row) for row in cursor.fetchall()]

    def update(self, record: CompanyUsers) -> bool:
        if record.company_user_id is None:
            raise ValueError("Cannot update CompanyUsers without CompanyUserId.")

        sql = """
            UPDATE security.CompanyUsers
            SET
                CompanyId = ?,
                UserId = ?,
                EmployeeId = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE CompanyUserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.user_id,
                    record.employee_id,
                    record.is_active,
                    record.company_user_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, company_user_id: int) -> bool:
        sql = """
            DELETE FROM security.CompanyUsers
            WHERE CompanyUserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (company_user_id,))
            return cursor.rowcount > 0
