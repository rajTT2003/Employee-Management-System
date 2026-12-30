from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.EmployeeScheduleAssignments import EmployeeScheduleAssignments
from src.repository.generic_repository import GenericRepository

class EmployeeScheduleAssignmentsRepository(GenericRepository[EmployeeScheduleAssignments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_schedule_assignments(row) -> EmployeeScheduleAssignments:
        return EmployeeScheduleAssignments(
            employee_schedule_assignment_id=row[0],
            employee_id=row[1],
            schedule_id=row[2],
            effective_from=row[3],
            effective_to=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: EmployeeScheduleAssignments) -> int:
        sql = """
            INSERT INTO attendance.EmployeeScheduleAssignments
            (
                EmployeeId,
                ScheduleId,
                EffectiveFrom,
                EffectiveTo
            )
            OUTPUT INSERTED.EmployeeScheduleAssignmentId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.schedule_id,
                    record.effective_from,
                    record.effective_to
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeScheduleAssignments creation did not return an ID.")
            return result[0]

    def get_by_id(self, employee_schedule_assignment_id: int) -> Optional[EmployeeScheduleAssignments]:
        sql = """
            SELECT
                EmployeeScheduleAssignmentId,
                EmployeeId,
                ScheduleId,
                EffectiveFrom,
                EffectiveTo,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeScheduleAssignments
            WHERE EmployeeScheduleAssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_schedule_assignment_id,))
            row = cursor.fetchone()
            return self._map_employee_schedule_assignments(row) if row else None

    def get_all(self) -> List[EmployeeScheduleAssignments]:
        sql = """
            SELECT
                EmployeeScheduleAssignmentId,
                EmployeeId,
                ScheduleId,
                EffectiveFrom,
                EffectiveTo,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeScheduleAssignments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_schedule_assignments(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeScheduleAssignments) -> bool:
        if record.employee_schedule_assignment_id is None:
            raise ValueError("Cannot update EmployeeScheduleAssignments without EmployeeScheduleAssignmentId.")

        sql = """
            UPDATE attendance.EmployeeScheduleAssignments
            SET
                EmployeeId = ?,
                ScheduleId = ?,
                EffectiveFrom = ?,
                EffectiveTo = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EmployeeScheduleAssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.schedule_id,
                    record.effective_from,
                    record.effective_to,
                    record.employee_schedule_assignment_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, employee_schedule_assignment_id: int) -> bool:
        sql = """
            DELETE FROM attendance.EmployeeScheduleAssignments
            WHERE EmployeeScheduleAssignmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_schedule_assignment_id,))
            return cursor.rowcount > 0
