from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.EmployeeAssignments import EmployeeAssignments
from src.repository.hr.employeeAssignments_repository import EmployeeAssignmentsRepository
from src.dto.hr.EmployeeAssignments_dto import (
    EmployeeAssignmentsCreateDTO,
    EmployeeAssignmentsUpdateDTO,
    EmployeeAssignmentsResponseDTO
)


class EmployeeAssignmentsService:
    def __init__(self, repository: EmployeeAssignmentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeeassignments_data(dto: EmployeeAssignmentsCreateDTO) -> EmployeeAssignments:
        record = EmployeeAssignments(
            employee_id=dto.employee_id,
            branch_id=dto.branch_id,
            effective_from=dto.effective_from,
            department_id=dto.department_id,
            position_id=dto.position_id,
            effective_to=dto.effective_to,
            is_primary=dto.is_primary
        )
        validate_record(record, required_fields=('employee_id', 'branch_id', 'effective_from', 'is_primary'))
        return record

    def create_employee_assignments(self, dto: EmployeeAssignmentsCreateDTO) -> int:
        record = self._validate_employeeassignments_data(dto)
        return self._repository.create(record)

    def get_active_for_employee(self, employee_id: int):
        return self._repository.get_active_for_employee(employee_id)
    def get_employee_assignments(self, record_id: int) -> Optional[EmployeeAssignmentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeAssignmentsResponseDTO.from_employee_assignments(record)
    def get_all_employee_assignments(self) -> List[EmployeeAssignmentsResponseDTO]:
        return [EmployeeAssignmentsResponseDTO.from_employee_assignments(record) for record in self._repository.get_all()]
    def update_employee_assignments(self, dto: EmployeeAssignmentsUpdateDTO) -> bool:
        record = EmployeeAssignments(
            assignment_id=dto.assignment_id,
            employee_id=dto.employee_id,
            branch_id=dto.branch_id,
            department_id=dto.department_id,
            position_id=dto.position_id,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to,
            is_primary=dto.is_primary
        )
        validate_record(record, required_fields=('employee_id', 'branch_id', 'effective_from', 'is_primary'))
        return self._repository.update(record)

    def delete_employee_assignments(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
