from typing import Any, List, Optional

from src.database.database import Database
from src.models.security.RefreshTokens import RefreshTokens
from src.repository.generic_repository import GenericRepository

class RefreshTokensRepository(GenericRepository[RefreshTokens, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_refresh_tokens(row) -> RefreshTokens:
        return RefreshTokens(
            refresh_token_id=row[0],
            user_id=row[1],
            token_hash=row[2],
            expires_at=row[3],
            revoked_at=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: RefreshTokens) -> int:
        sql = """
            INSERT INTO security.RefreshTokens
            (
                UserId,
                TokenHash,
                ExpiresAt,
                RevokedAt
            )
            OUTPUT INSERTED.RefreshTokenId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.user_id,
                    record.token_hash,
                    record.expires_at,
                    record.revoked_at
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("RefreshTokens creation did not return an ID.")
            return result[0]

    def get_by_id(self, refresh_token_id: int) -> Optional[RefreshTokens]:
        sql = """
            SELECT
                RefreshTokenId,
                UserId,
                TokenHash,
                ExpiresAt,
                RevokedAt,
                CreatedAt,
                UpdatedAt
            FROM security.RefreshTokens
            WHERE RefreshTokenId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (refresh_token_id,))
            row = cursor.fetchone()
            return self._map_refresh_tokens(row) if row else None

    def get_all(self) -> List[RefreshTokens]:
        sql = """
            SELECT
                RefreshTokenId,
                UserId,
                TokenHash,
                ExpiresAt,
                RevokedAt,
                CreatedAt,
                UpdatedAt
            FROM security.RefreshTokens
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_refresh_tokens(row) for row in cursor.fetchall()]

    def update(self, record: RefreshTokens) -> bool:
        if record.refresh_token_id is None:
            raise ValueError("Cannot update RefreshTokens without RefreshTokenId.")

        sql = """
            UPDATE security.RefreshTokens
            SET
                UserId = ?,
                TokenHash = ?,
                ExpiresAt = ?,
                RevokedAt = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE RefreshTokenId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.user_id,
                    record.token_hash,
                    record.expires_at,
                    record.revoked_at,
                    record.refresh_token_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, refresh_token_id: int) -> bool:
        sql = """
            DELETE FROM security.RefreshTokens
            WHERE RefreshTokenId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (refresh_token_id,))
            return cursor.rowcount > 0
