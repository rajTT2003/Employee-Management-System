from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.EmployeeAllowances import EmployeeAllowances
from src.repository.generic_repository import GenericRepository

class EmployeeAllowancesRepository(GenericRepository[EmployeeAllowances, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_allowances(row) -> EmployeeAllowances:
        return EmployeeAllowances(
            employee_allowance_id=row[0],
            employee_id=row[1],
            earning_type_id=row[2],
            amount=row[3],
            frequency=row[4],
            start_date=row[5],
            end_date=row[6],
            is_active=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: EmployeeAllowances) -> int:
        sql = """
            INSERT INTO hr.EmployeeAllowances
            (
                EmployeeId,
                EarningTypeId,
                Amount,
                Frequency,
                StartDate,
                EndDate,
                IsActive
            )
            OUTPUT INSERTED.EmployeeAllowanceId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.earning_type_id,
                    record.amount,
                    record.frequency,
                    record.start_date,
                    record.end_date,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeAllowances creation did not return an ID.")
            return result[0]

    def get_by_id(self, employee_allowance_id: int) -> Optional[EmployeeAllowances]:
        sql = """
            SELECT
                EmployeeAllowanceId,
                EmployeeId,
                EarningTypeId,
                Amount,
                Frequency,
                StartDate,
                EndDate,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeAllowances
            WHERE EmployeeAllowanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_allowance_id,))
            row = cursor.fetchone()
            return self._map_employee_allowances(row) if row else None

    def get_all(self) -> List[EmployeeAllowances]:
        sql = """
            SELECT
                EmployeeAllowanceId,
                EmployeeId,
                EarningTypeId,
                Amount,
                Frequency,
                StartDate,
                EndDate,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeAllowances
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_allowances(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeAllowances) -> bool:
        if record.employee_allowance_id is None:
            raise ValueError("Cannot update EmployeeAllowances without EmployeeAllowanceId.")

        sql = """
            UPDATE hr.EmployeeAllowances
            SET
                EmployeeId = ?,
                EarningTypeId = ?,
                Amount = ?,
                Frequency = ?,
                StartDate = ?,
                EndDate = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EmployeeAllowanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.earning_type_id,
                    record.amount,
                    record.frequency,
                    record.start_date,
                    record.end_date,
                    record.is_active,
                    record.employee_allowance_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, employee_allowance_id: int) -> bool:
        sql = """
            DELETE FROM hr.EmployeeAllowances
            WHERE EmployeeAllowanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_allowance_id,))
            return cursor.rowcount > 0
