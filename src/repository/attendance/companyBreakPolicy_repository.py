from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.CompanyBreakPolicy import CompanyBreakPolicy
from src.repository.generic_repository import GenericRepository


class CompanyBreakPolicyRepository(GenericRepository[CompanyBreakPolicy, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_company_break_policy(row) -> CompanyBreakPolicy:
        return CompanyBreakPolicy(
            break_policy_id=row[0],
            company_id=row[1],
            policy_name=row[2],
            effective_from=row[3],
            effective_to=row[4],
            is_active=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: CompanyBreakPolicy) -> int:
        sql = """
            INSERT INTO attendance.CompanyBreakPolicies
            (
                CompanyId,
                PolicyName,
                EffectiveFrom,
                EffectiveTo,
                IsActive
            )
            OUTPUT INSERTED.BreakPolicyId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.policy_name,
                    record.effective_from,
                    record.effective_to,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError(
                    "Company break policy creation did not return an ID."
                )
            return result[0]

    def get_by_id(self, break_policy_id: int) -> Optional[CompanyBreakPolicy]:
        sql = """
            SELECT
                BreakPolicyId,
                CompanyId,
                PolicyName,
                EffectiveFrom,
                EffectiveTo,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM attendance.CompanyBreakPolicies
            WHERE BreakPolicyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_policy_id,))
            row = cursor.fetchone()
            return self._map_company_break_policy(row) if row else None

    def get_all(self) -> List[CompanyBreakPolicy]:
        sql = """
            SELECT
                BreakPolicyId,
                CompanyId,
                PolicyName,
                EffectiveFrom,
                EffectiveTo,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM attendance.CompanyBreakPolicies
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [
                self._map_company_break_policy(row)
                for row in cursor.fetchall()
            ]

    def update(self, record: CompanyBreakPolicy) -> bool:
        if record.break_policy_id is None:
            raise ValueError(
                "Cannot update a company break policy without BreakPolicyId."
            )

        sql = """
            UPDATE attendance.CompanyBreakPolicies
            SET
                CompanyId = ?,
                PolicyName = ?,
                EffectiveFrom = ?,
                EffectiveTo = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE BreakPolicyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.policy_name,
                    record.effective_from,
                    record.effective_to,
                    record.is_active,
                    record.break_policy_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, break_policy_id: int) -> bool:
        sql = """
            DELETE FROM attendance.CompanyBreakPolicies
            WHERE BreakPolicyId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_policy_id,))
            return cursor.rowcount > 0
