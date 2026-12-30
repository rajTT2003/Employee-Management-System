from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.Users import Users
from src.repository.generic_repository import GenericRepository

class UsersRepository(GenericRepository[Users, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_users(row) -> Users:
        return Users(
            user_id=row[0],
            email=row[1],
            password_hash=row[2],
            is_active=row[3],
            created_at=row[4],
            updated_at=row[5]
        )

    def create(self, record: Users) -> int:
        sql = """
            INSERT INTO security.Users
            (
                Email,
                PasswordHash,
                IsActive
            )
            OUTPUT INSERTED.UserId
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.email,
                    record.password_hash,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Users creation did not return an ID.")
            return result[0]

    def get_by_id(self, user_id: int) -> Optional[Users]:
        sql = """
            SELECT
                UserId,
                Email,
                PasswordHash,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM security.Users
            WHERE UserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (user_id,))
            row = cursor.fetchone()
            return self._map_users(row) if row else None

    def get_all(self) -> List[Users]:
        sql = """
            SELECT
                UserId,
                Email,
                PasswordHash,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM security.Users
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_users(row) for row in cursor.fetchall()]

    def update(self, record: Users) -> bool:
        if record.user_id is None:
            raise ValueError("Cannot update Users without UserId.")

        sql = """
            UPDATE security.Users
            SET
                Email = ?,
                PasswordHash = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE UserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.email,
                    record.password_hash,
                    record.is_active,
                    record.user_id
                )
            )
            return cursor.rowcount > 0


    def get_by_email(self, email: str) -> Optional[Users]:
        sql = '''
            SELECT
                UserId,
                Email,
                PasswordHash,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM security.Users
            WHERE Email = ?
        '''
        with self._cursor() as cursor:
            cursor.execute(sql, (email))
            row = cursor.fetchone()
            return self._map_users(row) if row else None

        

    def delete(self, user_id: int) -> bool:
        sql = """
            DELETE FROM security.Users
            WHERE UserId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (user_id,))
            return cursor.rowcount > 0
