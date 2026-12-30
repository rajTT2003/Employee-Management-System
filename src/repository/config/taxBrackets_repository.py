from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.TaxBrackets import TaxBrackets
from src.repository.generic_repository import GenericRepository

class TaxBracketsRepository(GenericRepository[TaxBrackets, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_tax_brackets(row) -> TaxBrackets:
        return TaxBrackets(
            tax_bracket_id=row[0],
            tax_rule_id=row[1],
            lower_limit=row[2],
            upper_limit=row[3],
            rate_percent=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: TaxBrackets) -> int:
        sql = """
            INSERT INTO config.TaxBrackets
            (
                TaxRuleId,
                LowerLimit,
                UpperLimit,
                RatePercent
            )
            OUTPUT INSERTED.TaxBracketId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.tax_rule_id,
                    record.lower_limit,
                    record.upper_limit,
                    record.rate_percent
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("TaxBrackets creation did not return an ID.")
            return result[0]

    def get_by_id(self, tax_bracket_id: int) -> Optional[TaxBrackets]:
        sql = """
            SELECT
                TaxBracketId,
                TaxRuleId,
                LowerLimit,
                UpperLimit,
                RatePercent,
                CreatedAt,
                UpdatedAt
            FROM config.TaxBrackets
            WHERE TaxBracketId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (tax_bracket_id,))
            row = cursor.fetchone()
            return self._map_tax_brackets(row) if row else None

    def get_all(self) -> List[TaxBrackets]:
        sql = """
            SELECT
                TaxBracketId,
                TaxRuleId,
                LowerLimit,
                UpperLimit,
                RatePercent,
                CreatedAt,
                UpdatedAt
            FROM config.TaxBrackets
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_tax_brackets(row) for row in cursor.fetchall()]

    def update(self, record: TaxBrackets) -> bool:
        if record.tax_bracket_id is None:
            raise ValueError("Cannot update TaxBrackets without TaxBracketId.")

        sql = """
            UPDATE config.TaxBrackets
            SET
                TaxRuleId = ?,
                LowerLimit = ?,
                UpperLimit = ?,
                RatePercent = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE TaxBracketId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.tax_rule_id,
                    record.lower_limit,
                    record.upper_limit,
                    record.rate_percent,
                    record.tax_bracket_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, tax_bracket_id: int) -> bool:
        sql = """
            DELETE FROM config.TaxBrackets
            WHERE TaxBracketId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (tax_bracket_id,))
            return cursor.rowcount > 0
