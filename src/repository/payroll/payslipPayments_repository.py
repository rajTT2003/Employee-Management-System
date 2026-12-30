from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayslipPayments import PayslipPayments
from src.repository.generic_repository import GenericRepository

class PayslipPaymentsRepository(GenericRepository[PayslipPayments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payslip_payments(row) -> PayslipPayments:
        return PayslipPayments(
            payment_id=row[0],
            payslip_id=row[1],
            amount=row[2],
            payment_method=row[3],
            payment_reference=row[4],
            payment_date=row[5],
            status=row[6],
            created_at=row[7],
            updated_at=row[8]
        )

    def create(self, record: PayslipPayments) -> int:
        sql = """
            INSERT INTO payroll.PayslipPayments
            (
                PayslipId,
                Amount,
                PaymentMethod,
                PaymentReference,
                PaymentDate,
                Status
            )
            OUTPUT INSERTED.PaymentId
            VALUES (?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.amount,
                    record.payment_method,
                    record.payment_reference,
                    record.payment_date,
                    record.status
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayslipPayments creation did not return an ID.")
            return result[0]

    def get_by_id(self, payment_id: int) -> Optional[PayslipPayments]:
        sql = """
            SELECT
                PaymentId,
                PayslipId,
                Amount,
                PaymentMethod,
                PaymentReference,
                PaymentDate,
                Status,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipPayments
            WHERE PaymentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payment_id,))
            row = cursor.fetchone()
            return self._map_payslip_payments(row) if row else None

    def get_all(self) -> List[PayslipPayments]:
        sql = """
            SELECT
                PaymentId,
                PayslipId,
                Amount,
                PaymentMethod,
                PaymentReference,
                PaymentDate,
                Status,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayslipPayments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payslip_payments(row) for row in cursor.fetchall()]

    def update(self, record: PayslipPayments) -> bool:
        if record.payment_id is None:
            raise ValueError("Cannot update PayslipPayments without PaymentId.")

        sql = """
            UPDATE payroll.PayslipPayments
            SET
                PayslipId = ?,
                Amount = ?,
                PaymentMethod = ?,
                PaymentReference = ?,
                PaymentDate = ?,
                Status = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PaymentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.payslip_id,
                    record.amount,
                    record.payment_method,
                    record.payment_reference,
                    record.payment_date,
                    record.status,
                    record.payment_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, payment_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayslipPayments
            WHERE PaymentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payment_id,))
            return cursor.rowcount > 0
