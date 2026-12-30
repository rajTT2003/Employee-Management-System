from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.EmployeeAssignments import EmployeeAssignments
from src.repository.generic_repository import GenericRepository

class EmployeeAssignmentsRepository(GenericRepository[EmployeeAssignments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_assignments(row) -> EmployeeAssignments:
        return EmployeeAssignments(
            assignment_id=row[0],
            employee_id=row[1],
            branch_id=row[2],
            department_id=row[3],
            position_id=row[4],
            effective_from=row[5],
            effective_to=row[6],
            is_primary=row[7],
            created_at=row[8],
            updated_at=row[9]
        )

    def create(self, record: EmployeeAssignments) -> int:
        sql = """
            INSERT INTO hr.EmployeeAssignments
            (
                EmployeeId,
                BranchId,
                DepartmentId,
                PositionId,
                EffectiveFrom,
                EffectiveTo,
                IsPrimary
            )
            OUTPUT INSERTED.AssignmentId
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.branch_id,
                    record.department_id,
                    record.position_id,
                    record.effective_from,
                    record.effective_to,
                    record.is_primary
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeAssignments creation did not return an ID.")
            return result[0]

    def get_by_id(self, assignment_id: int) -> Optional[EmployeeAssignments]:
        sql = """
            SELECT
                AssignmentId,
                EmployeeId,
                BranchId,
                DepartmentId,
                PositionId,
                EffectiveFrom,
                EffectiveTo,
                IsPrimary,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeAssignments
            WHERE AssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (assignment_id,))
            row = cursor.fetchone()
            return self._map_employee_assignments(row) if row else None

    def get_all(self) -> List[EmployeeAssignments]:
        sql = """
            SELECT
                AssignmentId,
                EmployeeId,
                BranchId,
                DepartmentId,
                PositionId,
                EffectiveFrom,
                EffectiveTo,
                IsPrimary,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeAssignments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_assignments(row) for row in cursor.fetchall()]

    def get_active_for_employee(self, employee_id: int) -> List[EmployeeAssignments]:
        sql = """
            SELECT
                AssignmentId,
                EmployeeId,
                BranchId,
                DepartmentId,
                PositionId,
                EffectiveFrom,
                EffectiveTo,
                IsPrimary,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeAssignments
            WHERE EmployeeId = ?
              AND EffectiveFrom <= CAST(GETUTCDATE() AS DATE)
              AND (EffectiveTo IS NULL OR EffectiveTo >= CAST(GETUTCDATE() AS DATE))
            ORDER BY IsPrimary DESC, EffectiveFrom DESC
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_id,))
            return [self._map_employee_assignments(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeAssignments) -> bool:
        if record.assignment_id is None:
            raise ValueError("Cannot update EmployeeAssignments without AssignmentId.")

        sql = """
            UPDATE hr.EmployeeAssignments
            SET
                EmployeeId = ?,
                BranchId = ?,
                DepartmentId = ?,
                PositionId = ?,
                EffectiveFrom = ?,
                EffectiveTo = ?,
                IsPrimary = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE AssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.branch_id,
                    record.department_id,
                    record.position_id,
                    record.effective_from,
                    record.effective_to,
                    record.is_primary,
                    record.assignment_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, assignment_id: int) -> bool:
        sql = """
            DELETE FROM hr.EmployeeAssignments
            WHERE AssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (assignment_id,))
            return cursor.rowcount > 0
