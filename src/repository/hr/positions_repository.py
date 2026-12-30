from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.Positions import Positions
from src.repository.generic_repository import GenericRepository

class PositionsRepository(GenericRepository[Positions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_positions(row) -> Positions:
        return Positions(
            position_id=row[0],
            company_id=row[1],
            position_name=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: Positions) -> int:
        sql = """
            INSERT INTO hr.Positions
            (
                CompanyId,
                PositionName
            )
            OUTPUT INSERTED.PositionId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.position_name
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Positions creation did not return an ID.")
            return result[0]

    def get_by_id(self, position_id: int) -> Optional[Positions]:
        sql = """
            SELECT
                PositionId,
                CompanyId,
                PositionName,
                CreatedAt,
                UpdatedAt
            FROM hr.Positions
            WHERE PositionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (position_id,))
            row = cursor.fetchone()
            return self._map_positions(row) if row else None

    def get_all(self) -> List[Positions]:
        sql = """
            SELECT
                PositionId,
                CompanyId,
                PositionName,
                CreatedAt,
                UpdatedAt
            FROM hr.Positions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_positions(row) for row in cursor.fetchall()]

    def update(self, record: Positions) -> bool:
        if record.position_id is None:
            raise ValueError("Cannot update Positions without PositionId.")

        sql = """
            UPDATE hr.Positions
            SET
                CompanyId = ?,
                PositionName = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PositionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.position_name,
                    record.position_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, position_id: int) -> bool:
        sql = """
            DELETE FROM hr.Positions
            WHERE PositionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (position_id,))
            return cursor.rowcount > 0
