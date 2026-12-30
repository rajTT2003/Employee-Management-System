from typing import Any, List, Optional

from src.database.database import Database
from src.models.payroll.PayrollRuns import PayrollRuns
from src.repository.generic_repository import GenericRepository

class PayrollRunsRepository(GenericRepository[PayrollRuns, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payroll_runs(row) -> PayrollRuns:
        return PayrollRuns(
            payroll_run_id=row[0],
            company_id=row[1],
            period_id=row[2],
            run_number=row[3],
            run_type=row[4],
            status=row[5],
            started_at=row[6],
            completed_at=row[7],
            processed_by=row[8],
            created_at=row[9],
            updated_at=row[10]
        )

    def create(self, record: PayrollRuns) -> int:
        sql = """
            INSERT INTO payroll.PayrollRuns
            (
                CompanyId,
                PeriodId,
                RunNumber,
                RunType,
                Status,
                StartedAt,
                CompletedAt,
                ProcessedBy
            )
            OUTPUT INSERTED.PayrollRunId
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.period_id,
                    record.run_number,
                    record.run_type,
                    record.status,
                    record.started_at,
                    record.completed_at,
                    record.processed_by
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayrollRuns creation did not return an ID.")
            return result[0]

    def get_by_id(self, payroll_run_id: int) -> Optional[PayrollRuns]:
        sql = """
            SELECT
                PayrollRunId,
                CompanyId,
                PeriodId,
                RunNumber,
                RunType,
                Status,
                StartedAt,
                CompletedAt,
                ProcessedBy,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayrollRuns
            WHERE PayrollRunId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payroll_run_id,))
            row = cursor.fetchone()
            return self._map_payroll_runs(row) if row else None

    def get_all(self) -> List[PayrollRuns]:
        sql = """
            SELECT
                PayrollRunId,
                CompanyId,
                PeriodId,
                RunNumber,
                RunType,
                Status,
                StartedAt,
                CompletedAt,
                ProcessedBy,
                CreatedAt,
                UpdatedAt
            FROM payroll.PayrollRuns
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payroll_runs(row) for row in cursor.fetchall()]

    def update(self, record: PayrollRuns) -> bool:
        if record.payroll_run_id is None:
            raise ValueError("Cannot update PayrollRuns without PayrollRunId.")

        sql = """
            UPDATE payroll.PayrollRuns
            SET
                CompanyId = ?,
                PeriodId = ?,
                RunNumber = ?,
                RunType = ?,
                Status = ?,
                StartedAt = ?,
                CompletedAt = ?,
                ProcessedBy = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PayrollRunId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.period_id,
                    record.run_number,
                    record.run_type,
                    record.status,
                    record.started_at,
                    record.completed_at,
                    record.processed_by,
                    record.payroll_run_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, payroll_run_id: int) -> bool:
        sql = """
            DELETE FROM payroll.PayrollRuns
            WHERE PayrollRunId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payroll_run_id,))
            return cursor.rowcount > 0
