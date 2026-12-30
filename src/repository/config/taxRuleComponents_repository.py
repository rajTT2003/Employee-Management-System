from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.TaxRuleComponents import TaxRuleComponents
from src.repository.generic_repository import GenericRepository

class TaxRuleComponentsRepository(GenericRepository[TaxRuleComponents, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_tax_rule_components(row) -> TaxRuleComponents:
        return TaxRuleComponents(
            component_id=row[0],
            tax_rule_id=row[1],
            component_name=row[2],
            calculation_type=row[3],
            calculation_basis=row[4],
            rate_percent=row[5],
            annual_threshold=row[6],
            annual_cap=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: TaxRuleComponents) -> int:
        sql = """
            INSERT INTO config.TaxRuleComponents
            (
                TaxRuleId,
                ComponentName,
                CalculationType,
                CalculationBasis,
                RatePercent,
                AnnualThreshold,
                AnnualCap
            )
            OUTPUT INSERTED.ComponentId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.tax_rule_id,
                    record.component_name,
                    record.calculation_type,
                    record.calculation_basis,
                    record.rate_percent,
                    record.annual_threshold,
                    record.annual_cap
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("TaxRuleComponents creation did not return an ID.")
            return result[0]

    def get_by_id(self, component_id: int) -> Optional[TaxRuleComponents]:
        sql = """
            SELECT
                ComponentId,
                TaxRuleId,
                ComponentName,
                CalculationType,
                CalculationBasis,
                RatePercent,
                AnnualThreshold,
                AnnualCap,
                CreatedAt,
                UpdatedAt
            FROM config.TaxRuleComponents
            WHERE ComponentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (component_id,))
            row = cursor.fetchone()
            return self._map_tax_rule_components(row) if row else None

    def get_all(self) -> List[TaxRuleComponents]:
        sql = """
            SELECT
                ComponentId,
                TaxRuleId,
                ComponentName,
                CalculationType,
                CalculationBasis,
                RatePercent,
                AnnualThreshold,
                AnnualCap,
                CreatedAt,
                UpdatedAt
            FROM config.TaxRuleComponents
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_tax_rule_components(row) for row in cursor.fetchall()]

    def update(self, record: TaxRuleComponents) -> bool:
        if record.component_id is None:
            raise ValueError("Cannot update TaxRuleComponents without ComponentId.")

        sql = """
            UPDATE config.TaxRuleComponents
            SET
                TaxRuleId = ?,
                ComponentName = ?,
                CalculationType = ?,
                CalculationBasis = ?,
                RatePercent = ?,
                AnnualThreshold = ?,
                AnnualCap = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE ComponentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.tax_rule_id,
                    record.component_name,
                    record.calculation_type,
                    record.calculation_basis,
                    record.rate_percent,
                    record.annual_threshold,
                    record.annual_cap,
                    record.component_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, component_id: int) -> bool:
        sql = """
            DELETE FROM config.TaxRuleComponents
            WHERE ComponentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (component_id,))
            return cursor.rowcount > 0
