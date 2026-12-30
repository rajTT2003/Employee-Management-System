from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.EmployeeLeaves import EmployeeLeaves
from src.repository.generic_repository import GenericRepository

class EmployeeLeavesRepository(GenericRepository[EmployeeLeaves, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_leaves(row) -> EmployeeLeaves:
        return EmployeeLeaves(
            employee_leave_id=row[0],
            employee_id=row[1],
            leave_type_id=row[2],
            start_date=row[3],
            end_date=row[4],
            status=row[5],
            approved_by=row[6],
            approved_at=row[7],
            reason=row[8],
            created_at=row[9],
            updated_at=row[10]
        )

    def create(self, record: EmployeeLeaves) -> int:
        sql = """
            INSERT INTO attendance.EmployeeLeaves
            (
                EmployeeId,
                LeaveTypeId,
                StartDate,
                EndDate,
                Status,
                ApprovedBy,
                ApprovedAt,
                Reason
            )
            OUTPUT INSERTED.EmployeeLeaveId
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.leave_type_id,
                    record.start_date,
                    record.end_date,
                    record.status,
                    record.approved_by,
                    record.approved_at,
                    record.reason
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeLeaves creation did not return an ID.")
            return result[0]

    def get_by_id(self, employee_leave_id: int) -> Optional[EmployeeLeaves]:
        sql = """
            SELECT
                EmployeeLeaveId,
                EmployeeId,
                LeaveTypeId,
                StartDate,
                EndDate,
                Status,
                ApprovedBy,
                ApprovedAt,
                Reason,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeLeaves
            WHERE EmployeeLeaveId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_leave_id,))
            row = cursor.fetchone()
            return self._map_employee_leaves(row) if row else None

    def get_all(self) -> List[EmployeeLeaves]:
        sql = """
            SELECT
                EmployeeLeaveId,
                EmployeeId,
                LeaveTypeId,
                StartDate,
                EndDate,
                Status,
                ApprovedBy,
                ApprovedAt,
                Reason,
                CreatedAt,
                UpdatedAt
            FROM attendance.EmployeeLeaves
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_leaves(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeLeaves) -> bool:
        if record.employee_leave_id is None:
            raise ValueError("Cannot update EmployeeLeaves without EmployeeLeaveId.")

        sql = """
            UPDATE attendance.EmployeeLeaves
            SET
                EmployeeId = ?,
                LeaveTypeId = ?,
                StartDate = ?,
                EndDate = ?,
                Status = ?,
                ApprovedBy = ?,
                ApprovedAt = ?,
                Reason = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EmployeeLeaveId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.leave_type_id,
                    record.start_date,
                    record.end_date,
                    record.status,
                    record.approved_by,
                    record.approved_at,
                    record.reason,
                    record.employee_leave_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, employee_leave_id: int) -> bool:
        sql = """
            DELETE FROM attendance.EmployeeLeaves
            WHERE EmployeeLeaveId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_leave_id,))
            return cursor.rowcount > 0
