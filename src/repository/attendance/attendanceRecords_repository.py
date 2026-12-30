from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.AttendanceRecords import AttendanceRecords
from src.repository.generic_repository import GenericRepository

class AttendanceRecordsRepository(GenericRepository[AttendanceRecords, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_attendance_record(row) -> AttendanceRecords:
        return AttendanceRecords(
            attendance_id=row[0],
            employee_id=row[1],
            attendance_date=row[2],
            attendance_status=row[3],
            clock_in=row[4],
            clock_out=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: AttendanceRecords) -> int:
        sql = """
            INSERT INTO attendance.AttendanceRecords
            (
                EmployeeId,
                AttendanceDate,
                AttendanceStatus,
                ClockIn,
                ClockOut
            )
            OUTPUT INSERTED.AttendanceId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.attendance_date,
                    record.attendance_status,
                    record.clock_in,
                    record.clock_out
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError(
                    "Attendance record creation did not return an Attendance ID."
                )
            return result[0]

    def get_by_id(self, attendance_id: int) -> Optional[AttendanceRecords]:
        sql = """
            SELECT
                AttendanceId,
                EmployeeId,
                AttendanceDate,
                AttendanceStatus,
                ClockIn,
                ClockOut,
                CreatedAt,
                UpdatedAt
            FROM attendance.AttendanceRecords
            WHERE AttendanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (attendance_id,))
            row = cursor.fetchone()
            return self._map_attendance_record(row) if row else None

    def get_all(self) -> List[AttendanceRecords]:
        sql = """
            SELECT
                AttendanceId,
                EmployeeId,
                AttendanceDate,
                AttendanceStatus,
                ClockIn,
                ClockOut,
                CreatedAt,
                UpdatedAt
            FROM attendance.AttendanceRecords
            ORDER BY AttendanceDate DESC, AttendanceId DESC
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_attendance_record(row) for row in cursor.fetchall()]

    def get_by_employee_id(self, employee_id: int) -> List[AttendanceRecords]:
        sql = """
            SELECT
                AttendanceId,
                EmployeeId,
                AttendanceDate,
                AttendanceStatus,
                ClockIn,
                ClockOut,
                CreatedAt,
                UpdatedAt
            FROM attendance.AttendanceRecords
            WHERE EmployeeId = ?
            ORDER BY AttendanceDate DESC, AttendanceId DESC
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_id,))
            return [self._map_attendance_record(row) for row in cursor.fetchall()]

    def update(self, record: AttendanceRecords) -> bool:
        if record.attendance_id is None:
            raise ValueError("Cannot update an attendance record without an AttendanceId.")

        sql = """
            UPDATE attendance.AttendanceRecords
            SET
                EmployeeId = ?,
                AttendanceDate = ?,
                AttendanceStatus = ?,
                ClockIn = ?,
                ClockOut = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE AttendanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.attendance_date,
                    record.attendance_status,
                    record.clock_in,
                    record.clock_out,
                    record.attendance_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, attendance_id: int) -> bool:
        sql = """
            DELETE FROM attendance.AttendanceRecords
            WHERE AttendanceId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (attendance_id,))
            return cursor.rowcount > 0
