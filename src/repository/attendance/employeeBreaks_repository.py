from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.EmployeeBreaks import EmployeeBreaks
from src.repository.generic_repository import GenericRepository

class EmployeeBreaksRepository(GenericRepository[EmployeeBreaks, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_breaks(row) -> EmployeeBreaks:
        return EmployeeBreaks(
            break_id=row[0],
            timesheet_id=row[1],
            schedule_break_id=row[2],
            break_start=row[3],
            break_end=row[4],
            break_minutes=row[5],
            is_paid=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: EmployeeBreaks) -> int:
        sql = """
            INSERT INTO attendance.EmployeeBreaks
            (
                TimesheetId,
                ScheduleBreakId,
                BreakStart,
                BreakEnd,
                IsPaid
            )
            OUTPUT INSERTED.BreakId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.timesheet_id,
                    record.schedule_break_id,
                    record.break_start,
                    record.break_end,
                    record.is_paid
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeBreaks creation did not return an ID.")
            return result[0]

    def get_by_id(self, break_id: int) -> Optional[EmployeeBreaks]:
        sql = """
            SELECT
                BreakId,
                TimesheetId,
                ScheduleBreakId,
                BreakStart,
                BreakEnd,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeBreaks
            WHERE BreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_id,))
            row = cursor.fetchone()
            return self._map_employee_breaks(row) if row else None

    def get_all(self) -> List[EmployeeBreaks]:
        sql = """
            SELECT
                BreakId,
                TimesheetId,
                ScheduleBreakId,
                BreakStart,
                BreakEnd,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeBreaks
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_breaks(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeBreaks) -> bool:
        if record.break_id is None:
            raise ValueError("Cannot update EmployeeBreaks without BreakId.")

        sql = """
            UPDATE attendance.EmployeeBreaks
            SET
                TimesheetId = ?,
                ScheduleBreakId = ?,
                BreakStart = ?,
                BreakEnd = ?,
                IsPaid = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE BreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.timesheet_id,
                    record.schedule_break_id,
                    record.break_start,
                    record.break_end,
                    record.is_paid,
                    record.break_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, break_id: int) -> bool:
        sql = """
            DELETE FROM attendance.EmployeeBreaks
            WHERE BreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (break_id,))
            return cursor.rowcount > 0
