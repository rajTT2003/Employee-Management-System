from typing import Any, List, Optional

from src.database.database import Database
from src.models.attendance.LeaveTypes import LeaveTypes
from src.repository.generic_repository import GenericRepository

class LeaveTypesRepository(GenericRepository[LeaveTypes, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_leave_types(row) -> LeaveTypes:
        return LeaveTypes(
            leave_type_id=row[0],
            company_id=row[1],
            leave_name=row[2],
            is_paid=row[3],
            created_at=row[4],
            updated_at=row[5]
        )

    def create(self, record: LeaveTypes) -> int:
        sql = """
            INSERT INTO attendance.LeaveTypes
            (
                CompanyId,
                LeaveName,
                IsPaid
            )
            OUTPUT INSERTED.LeaveTypeId
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.leave_name,
                    record.is_paid
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("LeaveTypes creation did not return an ID.")
            return result[0]

    def get_by_id(self, leave_type_id: int) -> Optional[LeaveTypes]:
        sql = """
            SELECT
                LeaveTypeId,
                CompanyId,
                LeaveName,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.LeaveTypes
            WHERE LeaveTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (leave_type_id,))
            row = cursor.fetchone()
            return self._map_leave_types(row) if row else None

    def get_all(self) -> List[LeaveTypes]:
        sql = """
            SELECT
                LeaveTypeId,
                CompanyId,
                LeaveName,
                IsPaid,
                CreatedAt,
                UpdatedAt
            FROM attendance.LeaveTypes
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_leave_types(row) for row in cursor.fetchall()]

    def update(self, record: LeaveTypes) -> bool:
        if record.leave_type_id is None:
            raise ValueError("Cannot update LeaveTypes without LeaveTypeId.")

        sql = """
            UPDATE attendance.LeaveTypes
            SET
                CompanyId = ?,
                LeaveName = ?,
                IsPaid = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE LeaveTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.leave_name,
                    record.is_paid,
                    record.leave_type_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, leave_type_id: int) -> bool:
        sql = """
            DELETE FROM attendance.LeaveTypes
            WHERE LeaveTypeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (leave_type_id,))
            return cursor.rowcount > 0
