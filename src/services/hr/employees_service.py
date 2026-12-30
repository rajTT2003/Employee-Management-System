from typing import List, Optional
from datetime import date

from src.services.validation import validate_record

from src.models.hr.Employees import Employees
from src.repository.hr.employees_repository import EmployeesRepository
from src.dto.hr.Employees_dto import (
    EmployeesCreateDTO,
    EmployeesUpdateDTO,
    EmployeesResponseDTO
)


class EmployeesService:
    def __init__(self, repository: EmployeesRepository):
        self._repository = repository

    @staticmethod
    def _validate_employees_data(dto: EmployeesCreateDTO) -> Employees:
        record = Employees(
            company_id=dto.company_id,
            employee_number=dto.employee_number,
            first_name=dto.first_name,
            last_name=dto.last_name,
            hire_date=dto.hire_date,
            branch_id=dto.branch_id,
            address_id=dto.address_id,
            email=dto.email,
            termination_date=dto.termination_date,
            employment_status=dto.employment_status
        )
        validate_record(record, required_fields=('company_id', 'employee_number', 'first_name', 'last_name', 'hire_date', 'employment_status'), enums={'employment_status': {'ACTIVE', 'INACTIVE', 'ON_LEAVE', 'TERMINATED'}}, lengths={'email': 150, 'employee_number': 50, 'employment_status': 30, 'first_name': 75, 'last_name': 75})
        return record

    def create_employees(self, dto: EmployeesCreateDTO) -> int:
        record = self._validate_employees_data(dto)
        return self._repository.create(record)

    def terminate_employee(
        self,
        employee_id: int,
        termination_date: date
    ) -> bool:
        employee = self._repository.get_by_id(employee_id)
        if employee is None:
            return False

        if termination_date < employee.hire_date:
            raise ValueError('Termination date cannot be before hire date.')

        return self._repository.update(
            Employees(
                employee_id=employee.employee_id,
                company_id=employee.company_id,
                branch_id=employee.branch_id,
                address_id=employee.address_id,
                employee_number=employee.employee_number,
                first_name=employee.first_name,
                last_name=employee.last_name,
                email=employee.email,
                hire_date=employee.hire_date,
                termination_date=termination_date,
                employment_status='TERMINATED'
            )
        )

    def reactivate_employee(self, employee_id: int) -> bool:
        employee = self._repository.get_by_id(employee_id)
        if employee is None:
            return False

        return self._repository.update(
            Employees(
                employee_id=employee.employee_id,
                company_id=employee.company_id,
                branch_id=employee.branch_id,
                address_id=employee.address_id,
                employee_number=employee.employee_number,
                first_name=employee.first_name,
                last_name=employee.last_name,
                email=employee.email,
                hire_date=employee.hire_date,
                termination_date=None,
                employment_status='ACTIVE'
            )
        )
    def get_employees(self, record_id: int) -> Optional[EmployeesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeesResponseDTO.from_employees(record)
    def get_all_employees(self) -> List[EmployeesResponseDTO]:
        return [EmployeesResponseDTO.from_employees(record) for record in self._repository.get_all()]
    def update_employees(self, dto: EmployeesUpdateDTO) -> bool:
        record = Employees(
            employee_id=dto.employee_id,
            company_id=dto.company_id,
            branch_id=dto.branch_id,
            address_id=dto.address_id,
            employee_number=dto.employee_number,
            first_name=dto.first_name,
            last_name=dto.last_name,
            email=dto.email,
            hire_date=dto.hire_date,
            termination_date=dto.termination_date,
            employment_status=dto.employment_status
        )
        validate_record(record, required_fields=('company_id', 'employee_number', 'first_name', 'last_name', 'hire_date', 'employment_status'), enums={'employment_status': {'ACTIVE', 'INACTIVE', 'ON_LEAVE', 'TERMINATED'}}, lengths={'email': 150, 'employee_number': 50, 'employment_status': 30, 'first_name': 75, 'last_name': 75})
        return self._repository.update(record)

    def delete_employees(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
