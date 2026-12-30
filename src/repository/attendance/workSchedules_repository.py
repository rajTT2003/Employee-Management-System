from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.WorkSchedules import WorkSchedules
from src.repository.generic_repository import GenericRepository

class WorkSchedulesRepository(GenericRepository[WorkSchedules, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_work_schedules(row) -> WorkSchedules:
        return WorkSchedules(
            schedule_id=row[0],
            company_id=row[1],
            schedule_name=row[2],
            start_time=row[3],
            end_time=row[4],
            hours_per_day=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: WorkSchedules) -> int:
        sql = """
            INSERT INTO attendance.WorkSchedules
            (
                CompanyId,
                ScheduleName,
                StartTime,
                EndTime,
                HoursPerDay
            )
            OUTPUT INSERTED.ScheduleId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.schedule_name,
                    record.start_time,
                    record.end_time,
                    record.hours_per_day
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("WorkSchedules creation did not return an ID.")
            return result[0]

    def get_by_id(self, schedule_id: int) -> Optional[WorkSchedules]:
        sql = """
            SELECT
                ScheduleId,
                CompanyId,
                ScheduleName,
                StartTime,
                EndTime,
                HoursPerDay,
                CreatedAt,
                UpdatedAt
            FROM attendance.WorkSchedules
            WHERE ScheduleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (schedule_id,))
            row = cursor.fetchone()
            return self._map_work_schedules(row) if row else None

    def get_all(self) -> List[WorkSchedules]:
        sql = """
            SELECT
                ScheduleId,
                CompanyId,
                ScheduleName,
                StartTime,
                EndTime,
                HoursPerDay,
                CreatedAt,
                UpdatedAt
            FROM attendance.WorkSchedules
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_work_schedules(row) for row in cursor.fetchall()]

    def update(self, record: WorkSchedules) -> bool:
        if record.schedule_id is None:
            raise ValueError("Cannot update WorkSchedules without ScheduleId.")

        sql = """
            UPDATE attendance.WorkSchedules
            SET
                CompanyId = ?,
                ScheduleName = ?,
                StartTime = ?,
                EndTime = ?,
                HoursPerDay = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE ScheduleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.schedule_name,
                    record.start_time,
                    record.end_time,
                    record.hours_per_day,
                    record.schedule_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, schedule_id: int) -> bool:
        sql = """
            DELETE FROM attendance.WorkSchedules
            WHERE ScheduleId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (schedule_id,))
            return cursor.rowcount > 0
