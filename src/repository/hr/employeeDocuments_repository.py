from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.EmployeeDocuments import EmployeeDocuments
from src.repository.generic_repository import GenericRepository

class EmployeeDocumentsRepository(GenericRepository[EmployeeDocuments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employee_documents(row) -> EmployeeDocuments:
        return EmployeeDocuments(
            document_id=row[0],
            employee_id=row[1],
            document_type=row[2],
            file_reference=row[3],
            uploaded_at=row[4],
            created_at=row[5],
            updated_at=row[6]
        )

    def create(self, record: EmployeeDocuments) -> int:
        sql = """
            INSERT INTO hr.EmployeeDocuments
            (
                EmployeeId,
                DocumentType,
                FileReference,
                UploadedAt
            )
            OUTPUT INSERTED.DocumentId
            VALUES (?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.document_type,
                    record.file_reference,
                    record.uploaded_at
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("EmployeeDocuments creation did not return an ID.")
            return result[0]

    def get_by_id(self, document_id: int) -> Optional[EmployeeDocuments]:
        sql = """
            SELECT
                DocumentId,
                EmployeeId,
                DocumentType,
                FileReference,
                UploadedAt,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeDocuments
            WHERE DocumentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (document_id,))
            row = cursor.fetchone()
            return self._map_employee_documents(row) if row else None

    def get_all(self) -> List[EmployeeDocuments]:
        sql = """
            SELECT
                DocumentId,
                EmployeeId,
                DocumentType,
                FileReference,
                UploadedAt,
                CreatedAt,
                UpdatedAt
            FROM hr.EmployeeDocuments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employee_documents(row) for row in cursor.fetchall()]

    def update(self, record: EmployeeDocuments) -> bool:
        if record.document_id is None:
            raise ValueError("Cannot update EmployeeDocuments without DocumentId.")

        sql = """
            UPDATE hr.EmployeeDocuments
            SET
                EmployeeId = ?,
                DocumentType = ?,
                FileReference = ?,
                UploadedAt = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE DocumentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.employee_id,
                    record.document_type,
                    record.file_reference,
                    record.uploaded_at,
                    record.document_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, document_id: int) -> bool:
        sql = """
            DELETE FROM hr.EmployeeDocuments
            WHERE DocumentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (document_id,))
            return cursor.rowcount > 0
