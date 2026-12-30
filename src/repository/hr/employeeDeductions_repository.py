from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.EmployeeDeductions import EmployeeDeductions
from src.repository.generic_repository import GenericRepository

class EmployeeDeductionsRepository(GenericRepository[EmployeeDeductions, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_deductions(row) -> EmployeeDeductions:
        return EmployeeDeductions(
            employee_deduction_id=row[0],
            employee_id=row[1],
            deduction_type_id=row[2],
            amount_or_rate=row[3],
            frequency=row[4],
            start_date=row[5],
            end_date=row[6],
            is_active=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: EmployeeDeductions) -> int:
        sql = """
            INSERT INTO hr.EmployeeDeductions
            (
                EmployeeId,
                DeductionTypeId,
                AmountOrRate,
                Frequency,
                StartDate,
                EndDate,
                IsActive
            )
            OUTPUT INSERTED.EmployeeDeductionId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.deduction_type_id,
                    record.amount_or_rate,
                    record.frequency,
                    record.start_date,
                    record.end_date,
                    record.is_active
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeDeductions creation did not return an ID.")
            return result[0]

    def get_by_id(self, employee_deduction_id: int) -> Optional[EmployeeDeductions]:
        sql = """
            SELECT
                EmployeeDeductionId,
                EmployeeId,
                DeductionTypeId,
                AmountOrRate,
                Frequency,
                StartDate,
                EndDate,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeDeductions
            WHERE EmployeeDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_deduction_id,))
            row = cursor.fetchone()
            return self._map_employee_deductions(row) if row else None

    def get_all(self) -> List[EmployeeDeductions]:
        sql = """
            SELECT
                EmployeeDeductionId,
                EmployeeId,
                DeductionTypeId,
                AmountOrRate,
                Frequency,
                StartDate,
                EndDate,
                IsActive,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeDeductions
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_deductions(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeDeductions) -> bool:
        if record.employee_deduction_id is None:
            raise ValueError("Cannot update EmployeeDeductions without EmployeeDeductionId.")

        sql = """
            UPDATE hr.EmployeeDeductions
            SET
                EmployeeId = ?,
                DeductionTypeId = ?,
                AmountOrRate = ?,
                Frequency = ?,
                StartDate = ?,
                EndDate = ?,
                IsActive = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EmployeeDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.deduction_type_id,
                    record.amount_or_rate,
                    record.frequency,
                    record.start_date,
                    record.end_date,
                    record.is_active,
                    record.employee_deduction_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, employee_deduction_id: int) -> bool:
        sql = """
            DELETE FROM hr.EmployeeDeductions
            WHERE EmployeeDeductionId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_deduction_id,))
            return cursor.rowcount > 0
