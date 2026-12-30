from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.TaxRules import TaxRules
from src.repository.generic_repository import GenericRepository

class TaxRulesRepository(GenericRepository[TaxRules, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_tax_rules(row) -> TaxRules:
        return TaxRules(
            tax_rule_id=row[0],
            country_code=row[1],
            tax_name=row[2],
            tax_type=row[3],
            effective_from=row[4],
            effective_to=row[5],
            is_active=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: TaxRules) -> int:
        sql = """
            INSERT INTO config.TaxRules
            (
                CountryCode,
                TaxName,
                TaxType,
                EffectiveFrom,
                EffectiveTo,
                IsActive
            )
            OUTPUT INSERTED.TaxRuleId
            VALUES (?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.tax_name,
                    record.tax_type,
                    record.effective_from,
                    record.effective_to,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("TaxRules creation did not return an ID.")
            return result[0]

    def get_by_id(self, tax_rule_id: int) -> Optional[TaxRules]:
        sql = """
            SELECT
                TaxRuleId,
                CountryCode,
                TaxName,
                TaxType,
                EffectiveFrom,
                EffectiveTo,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.TaxRules
            WHERE TaxRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (tax_rule_id,))
            row = cursor.fetchone()
            return self._map_tax_rules(row) if row else None

    def get_all(self) -> List[TaxRules]:
        sql = """
            SELECT
                TaxRuleId,
                CountryCode,
                TaxName,
                TaxType,
                EffectiveFrom,
                EffectiveTo,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM config.TaxRules
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_tax_rules(row) for row in cursor.fetchall()]

    def update(self, record: TaxRules) -> bool:
        if record.tax_rule_id is None:
            raise ValueError("Cannot update TaxRules without TaxRuleId.")

        sql = """
            UPDATE config.TaxRules
            SET
                CountryCode = ?,
                TaxName = ?,
                TaxType = ?,
                EffectiveFrom = ?,
                EffectiveTo = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE TaxRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.tax_name,
                    record.tax_type,
                    record.effective_from,
                    record.effective_to,
                    record.is_active,
                    record.tax_rule_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, tax_rule_id: int) -> bool:
        sql = """
            DELETE FROM config.TaxRules
            WHERE TaxRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (tax_rule_id,))
            return cursor.rowcount > 0
