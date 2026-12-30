from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.WorkScheduleBreaks import WorkScheduleBreaks
from src.repository.generic_repository import GenericRepository

class WorkScheduleBreaksRepository(GenericRepository[WorkScheduleBreaks, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_work_schedule_breaks(row) -> WorkScheduleBreaks:
        return WorkScheduleBreaks(
            schedule_break_id=row[0],
            schedule_id=row[1],
            break_name=row[2],
            break_start_time=row[3],
            break_end_time=row[4],
            break_minutes=row[5],
            is_paid=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: WorkScheduleBreaks) -> int:
        sql = """
            INSERT INTO attendance.WorkScheduleBreaks
            (
                ScheduleId,
                BreakName,
                BreakStartTime,
                BreakEndTime,
                IsPaid
            )
            OUTPUT INSERTED.ScheduleBreakId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.schedule_id,
                    record.break_name,
                    record.break_start_time,
                    record.break_end_time,
                    record.is_paid
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("WorkScheduleBreaks creation did not return an ID.")
            return result[0]

    def get_by_id(self, schedule_break_id: int) -> Optional[WorkScheduleBreaks]:
        sql = """
            SELECT
                ScheduleBreakId,
                ScheduleId,
                BreakName,
                BreakStartTime,
                BreakEndTime,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.WorkScheduleBreaks
            WHERE ScheduleBreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (schedule_break_id,))
            row = cursor.fetchone()
            return self._map_work_schedule_breaks(row) if row else None

    def get_all(self) -> List[WorkScheduleBreaks]:
        sql = """
            SELECT
                ScheduleBreakId,
                ScheduleId,
                BreakName,
                BreakStartTime,
                BreakEndTime,
                BreakMinutes,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.WorkScheduleBreaks
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_work_schedule_breaks(row) for row in cursor.fetchall()]

    def update(self, record: WorkScheduleBreaks) -> bool:
        if record.schedule_break_id is None:
            raise ValueError("Cannot update WorkScheduleBreaks without ScheduleBreakId.")

        sql = """
            UPDATE attendance.WorkScheduleBreaks
            SET
                ScheduleId = ?,
                BreakName = ?,
                BreakStartTime = ?,
                BreakEndTime = ?,
                IsPaid = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE ScheduleBreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.schedule_id,
                    record.break_name,
                    record.break_start_time,
                    record.break_end_time,
                    record.is_paid,
                    record.schedule_break_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, schedule_break_id: int) -> bool:
        sql = """
            DELETE FROM attendance.WorkScheduleBreaks
            WHERE ScheduleBreakId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (schedule_break_id,))
            return cursor.rowcount > 0
