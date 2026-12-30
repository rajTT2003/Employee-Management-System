from typing import Any, List, Optional

from src.database.database import Database
from src.models.hr.Employees import Employees
from src.repository.generic_repository import GenericRepository

class EmployeesRepository(GenericRepository[Employees, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_employees(row) -> Employees:
        return Employees(
            employee_id=row[0],
            company_id=row[1],
            branch_id=row[2],
            address_id=row[3],
            employee_number=row[4],
            first_name=row[5],
            last_name=row[6],
            email=row[7],
            hire_date=row[8],
            termination_date=row[9],
            employment_status=row[10],
            created_at=row[11],
            updated_at=row[12]
        )

    def create(self, record: Employees) -> int:
        sql = """
            INSERT INTO hr.Employees
            (
                CompanyId,
                BranchId,
                AddressId,
                EmployeeNumber,
                FirstName,
                LastName,
                Email,
                HireDate,
                TerminationDate,
                EmploymentStatus
            )
            OUTPUT INSERTED.EmployeeId
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.branch_id,
                    record.address_id,
                    record.employee_number,
                    record.first_name,
                    record.last_name,
                    record.email,
                    record.hire_date,
                    record.termination_date,
                    record.employment_status
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Employees creation did not return an ID.")
            return result[0]

    def get_by_id(self, employee_id: int) -> Optional[Employees]:
        sql = """
            SELECT
                EmployeeId,
                CompanyId,
                BranchId,
                AddressId,
                EmployeeNumber,
                FirstName,
                LastName,
                Email,
                HireDate,
                TerminationDate,
                EmploymentStatus,
                CreatedAt,
                UpdatedAt
            FROM hr.Employees
            WHERE EmployeeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_id,))
            row = cursor.fetchone()
            return self._map_employees(row) if row else None

    def get_all(self) -> List[Employees]:
        sql = """
            SELECT
                EmployeeId,
                CompanyId,
                BranchId,
                AddressId,
                EmployeeNumber,
                FirstName,
                LastName,
                Email,
                HireDate,
                TerminationDate,
                EmploymentStatus,
                CreatedAt,
                UpdatedAt
            FROM hr.Employees
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_employees(row) for row in cursor.fetchall()]

    def update(self, record: Employees) -> bool:
        if record.employee_id is None:
            raise ValueError("Cannot update Employees without EmployeeId.")

        sql = """
            UPDATE hr.Employees
            SET
                CompanyId = ?,
                BranchId = ?,
                AddressId = ?,
                EmployeeNumber = ?,
                FirstName = ?,
                LastName = ?,
                Email = ?,
                HireDate = ?,
                TerminationDate = ?,
                EmploymentStatus = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE EmployeeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.branch_id,
                    record.address_id,
                    record.employee_number,
                    record.first_name,
                    record.last_name,
                    record.email,
                    record.hire_date,
                    record.termination_date,
                    record.employment_status,
                    record.employee_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, employee_id: int) -> bool:
        sql = """
            DELETE FROM hr.Employees
            WHERE EmployeeId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (employee_id,))
            return cursor.rowcount > 0
