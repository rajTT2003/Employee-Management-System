from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.CompanyBreakPolicyRules import CompanyBreakPolicyRules
from src.repository.generic_repository import GenericRepository

class CompanyBreakPolicyRulesRepository(GenericRepository[CompanyBreakPolicyRules, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_company_break_policy_rules(row) -> CompanyBreakPolicyRules:
        return CompanyBreakPolicyRules(
            break_policy_rule_id=row[0],
            break_policy_id=row[1],
            minimum_work_minutes=row[2],
            maximum_work_minutes=row[3],
            break_minutes=row[4],
            is_paid=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: CompanyBreakPolicyRules) -> int:
        sql = """
            INSERT INTO attendance.CompanyBreakPolicyRules
            (
                BreakPolicyId,
                MinimumWorkMinutes,
                MaximumWorkMinutes,
                BreakMinutes,
                IsPaid
            )
            OUTPUT INSERTED.BreakPolicyRuleId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.break_policy_id,
                    record.minimum_work_minutes,
                    record.maximum_work_minutes,
                    record.break_minutes,
                    record.is_paid
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("CompanyBreakPolicyRules creation did not return an ID.")
            return result[0]

    def get_by_id(self, break_policy_rule_id: int) -> Optional[CompanyBreakPolicyRules]:
        sql = """
            SELECT
                BreakPolicyRuleId,
                BreakPolicyId,
                MinimumWorkMinutes,
                MaximumWorkMinutes,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.CompanyBreakPolicyRules
            WHERE BreakPolicyRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_policy_rule_id,))
            row = cursor.fetchone()
            return self._map_company_break_policy_rules(row) if row else None

    def get_all(self) -> List[CompanyBreakPolicyRules]:
        sql = """
            SELECT
                BreakPolicyRuleId,
                BreakPolicyId,
                MinimumWorkMinutes,
                MaximumWorkMinutes,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.CompanyBreakPolicyRules
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_company_break_policy_rules(row) for row in cursor.fetchall()]

    def update(self, record: CompanyBreakPolicyRules) -> bool:
        if record.break_policy_rule_id is None:
            raise ValueError("Cannot update CompanyBreakPolicyRules without BreakPolicyRuleId.")

        sql = """
            UPDATE attendance.CompanyBreakPolicyRules
            SET
                BreakPolicyId = ?,
                MinimumWorkMinutes = ?,
                MaximumWorkMinutes = ?,
                BreakMinutes = ?,
                IsPaid = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE BreakPolicyRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.break_policy_id,
                    record.minimum_work_minutes,
                    record.maximum_work_minutes,
                    record.break_minutes,
                    record.is_paid,
                    record.break_policy_rule_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, break_policy_rule_id: int) -> bool:
        sql = """
            DELETE FROM attendance.CompanyBreakPolicyRules
            WHERE BreakPolicyRuleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_policy_rule_id,))
            return cursor.rowcount > 0
