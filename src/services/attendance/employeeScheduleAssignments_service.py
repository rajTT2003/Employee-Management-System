from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.EmployeeScheduleAssignments import EmployeeScheduleAssignments
from src.repository.attendance.employeeScheduleAssignments_repository import EmployeeScheduleAssignmentsRepository
from src.dto.attendance.EmployeeScheduleAssignments_dto import (
    EmployeeScheduleAssignmentsCreateDTO,
    EmployeeScheduleAssignmentsUpdateDTO,
    EmployeeScheduleAssignmentsResponseDTO
)


class EmployeeScheduleAssignmentsService:
    def __init__(self, repository: EmployeeScheduleAssignmentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeescheduleassignments_data(dto: EmployeeScheduleAssignmentsCreateDTO) -> EmployeeScheduleAssignments:
        record = EmployeeScheduleAssignments(
            employee_id=dto.employee_id,
            schedule_id=dto.schedule_id,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to
        )
        validate_record(record, required_fields=('employee_id', 'schedule_id', 'effective_from'))
        return record

    def create_employee_schedule_assignments(self, dto: EmployeeScheduleAssignmentsCreateDTO) -> int:
        record = self._validate_employeescheduleassignments_data(dto)
        return self._repository.create(record)
    def get_employee_schedule_assignments(self, record_id: int) -> Optional[EmployeeScheduleAssignmentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeScheduleAssignmentsResponseDTO.from_employee_schedule_assignments(record)
    def get_all_employee_schedule_assignments(self) -> List[EmployeeScheduleAssignmentsResponseDTO]:
        return [EmployeeScheduleAssignmentsResponseDTO.from_employee_schedule_assignments(record) for record in self._repository.get_all()]
    def update_employee_schedule_assignments(self, dto: EmployeeScheduleAssignmentsUpdateDTO) -> bool:
        record = EmployeeScheduleAssignments(
            employee_schedule_assignment_id=dto.employee_schedule_assignment_id,
            employee_id=dto.employee_id,
            schedule_id=dto.schedule_id,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to
        )
        validate_record(record, required_fields=('employee_id', 'schedule_id', 'effective_from'))
        return self._repository.update(record)

    def delete_employee_schedule_assignments(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
