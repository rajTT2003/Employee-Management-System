from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.Departments import Departments
from src.repository.generic_repository import GenericRepository

class DepartmentsRepository(GenericRepository[Departments, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_departments(row) -> Departments:
        return Departments(
            department_id=row[0],
            company_id=row[1],
            department_name=row[2],
            created_at=row[3],
            updated_at=row[4]
        )

    def create(self, record: Departments) -> int:
        sql = """
            INSERT INTO hr.Departments
            (
                CompanyId,
                DepartmentName
            )
            OUTPUT INSERTED.DepartmentId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.department_name
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Departments creation did not return an ID.")
            return result[0]

    def get_by_id(self, department_id: int) -> Optional[Departments]:
        sql = """
            SELECT
                DepartmentId,
                CompanyId,
                DepartmentName,
                CreatedAt,
                UpdatedAt
            FROM hr.Departments
            WHERE DepartmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (department_id,))
            row = cursor.fetchone()
            return self._map_departments(row) if row else None

    def get_all(self) -> List[Departments]:
        sql = """
            SELECT
                DepartmentId,
                CompanyId,
                DepartmentName,
                CreatedAt,
                UpdatedAt
            FROM hr.Departments
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_departments(row) for row in cursor.fetchall()]

    def update(self, record: Departments) -> bool:
        if record.department_id is None:
            raise ValueError("Cannot update Departments without DepartmentId.")

        sql = """
            UPDATE hr.Departments
            SET
                CompanyId = ?,
                DepartmentName = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE DepartmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.department_name,
                    record.department_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, department_id: int) -> bool:
        sql = """
            DELETE FROM hr.Departments
            WHERE DepartmentId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (department_id,))
            return cursor.rowcount > 0
