from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.Timesheets import Timesheets
from src.repository.generic_repository import GenericRepository

class TimesheetsRepository(GenericRepository[Timesheets, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_timesheets(row) -> Timesheets:
        return Timesheets(
            timesheet_id=row[0],
            employee_id=row[1],
            earning_type_id=row[2],
            work_date=row[3],
            schedule_id=row[4],
            clock_in=row[5],
            clock_out=row[6],
            break_minutes=row[7],
            hours_worked=row[8],
            status=row[9],
            approved_by=row[10],
            approved_at=row[11],
            created_at=row[12],
            updated_at=row[13]
        )

    def create(self, record: Timesheets) -> int:
        sql = """
            INSERT INTO attendance.Timesheets
            (
                EmployeeId,
                EarningTypeId,
                WorkDate,
                ScheduleId,
                ClockIn,
                ClockOut,
                BreakMinutes,
                HoursWorked,
                Status,
                ApprovedBy,
                ApprovedAt
            )
            OUTPUT INSERTED.TimesheetId
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.earning_type_id,
                    record.work_date,
                    record.schedule_id,
                    record.clock_in,
                    record.clock_out,
                    record.break_minutes,
                    record.hours_worked,
                    record.status,
                    record.approved_by,
                    record.approved_at
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Timesheets creation did not return an ID.")
            return result[0]

    def get_by_id(self, timesheet_id: int) -> Optional[Timesheets]:
        sql = """
            SELECT
                TimesheetId,
                EmployeeId,
                EarningTypeId,
                WorkDate,
                ScheduleId,
                ClockIn,
                ClockOut,
                BreakMinutes,
                HoursWorked,
                Status,
                ApprovedBy,
                ApprovedAt,
                CreatedAt,
                UpdatedAt
            FROM attendance.Timesheets
            WHERE TimesheetId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (timesheet_id,))
            row = cursor.fetchone()
            return self._map_timesheets(row) if row else None

    def get_all(self) -> List[Timesheets]:
        sql = """
            SELECT
                TimesheetId,
                EmployeeId,
                EarningTypeId,
                WorkDate,
                ScheduleId,
                ClockIn,
                ClockOut,
                BreakMinutes,
                HoursWorked,
                Status,
                ApprovedBy,
                ApprovedAt,
                CreatedAt,
                UpdatedAt
            FROM attendance.Timesheets
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_timesheets(row) for row in cursor.fetchall()]

    def update(self, record: Timesheets) -> bool:
        if record.timesheet_id is None:
            raise ValueError("Cannot update Timesheets without TimesheetId.")

        sql = """
            UPDATE attendance.Timesheets
            SET
                EmployeeId = ?,
                EarningTypeId = ?,
                WorkDate = ?,
                ScheduleId = ?,
                ClockIn = ?,
                ClockOut = ?,
                BreakMinutes = ?,
                HoursWorked = ?,
                Status = ?,
                ApprovedBy = ?,
                ApprovedAt = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE TimesheetId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.earning_type_id,
                    record.work_date,
                    record.schedule_id,
                    record.clock_in,
                    record.clock_out,
                    record.break_minutes,
                    record.hours_worked,
                    record.status,
                    record.approved_by,
                    record.approved_at,
                    record.timesheet_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, timesheet_id: int) -> bool:
        sql = """
            DELETE FROM attendance.Timesheets
            WHERE TimesheetId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (timesheet_id,))
            return cursor.rowcount > 0
