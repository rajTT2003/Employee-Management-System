from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipApprovals import PayslipApprovals
from src.repository.generic_repository import GenericRepository

class PayslipApprovalsRepository(GenericRepository[PayslipApprovals, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_approvals(row) -> PayslipApprovals:
        return PayslipApprovals(
            approval_id=row[0],
            payslip_id=row[1],
            approved_by=row[2],
            approval_status=row[3],
            approved_at=row[4],
            comments=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: PayslipApprovals) -> int:
        sql = """
            INSERT INTO payroll.PayslipApprovals
            (
                PayslipId,
                ApprovedBy,
                ApprovalStatus,
                ApprovedAt,
                Comments
            )
            OUTPUT INSERTED.ApprovalId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.approved_by,
                    record.approval_status,
                    record.approved_at,
                    record.comments
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipApprovals creation did not return an ID.")
            return result[0]

    def get_by_id(self, approval_id: int) -> Optional[PayslipApprovals]:
        sql = """
            SELECT
                ApprovalId,
                PayslipId,
                ApprovedBy,
                ApprovalStatus,
                ApprovedAt,
                Comments,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipApprovals
            WHERE ApprovalId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (approval_id,))
            row = cursor.fetchone()
            return self._map_payslip_approvals(row) if row else None

    def get_all(self) -> List[PayslipApprovals]:
        sql = """
            SELECT
                ApprovalId,
                PayslipId,
                ApprovedBy,
                ApprovalStatus,
                ApprovedAt,
                Comments,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipApprovals
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_approvals(row) for row in cursor.fetchall()]

    def update(self, record: PayslipApprovals) -> bool:
        if record.approval_id is None:
            raise ValueError("Cannot update PayslipApprovals without ApprovalId.")

        sql = """
            UPDATE payroll.PayslipApprovals
            SET
                PayslipId = ?,
                ApprovedBy = ?,
                ApprovalStatus = ?,
                ApprovedAt = ?,
                Comments = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE ApprovalId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.approved_by,
                    record.approval_status,
                    record.approved_at,
                    record.comments,
                    record.approval_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, approval_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipApprovals
            WHERE ApprovalId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (approval_id,))
            return cursor.rowcount > 0
