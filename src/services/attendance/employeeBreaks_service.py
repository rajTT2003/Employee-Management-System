from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.EmployeeBreaks import EmployeeBreaks
from src.repository.attendance.employeeBreaks_repository import EmployeeBreaksRepository
from src.dto.attendance.EmployeeBreaks_dto import (
    EmployeeBreaksCreateDTO,
    EmployeeBreaksUpdateDTO,
    EmployeeBreaksResponseDTO
)


class EmployeeBreaksService:
    def __init__(self, repository: EmployeeBreaksRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeebreaks_data(dto: EmployeeBreaksCreateDTO) -> EmployeeBreaks:
        record = EmployeeBreaks(
            timesheet_id=dto.timesheet_id,
            break_start=dto.break_start,
            schedule_break_id=dto.schedule_break_id,
            break_end=dto.break_end,
            break_minutes=dto.break_minutes,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('timesheet_id', 'break_start', 'is_paid'))
        return record

    def create_employee_breaks(self, dto: EmployeeBreaksCreateDTO) -> int:
        record = self._validate_employeebreaks_data(dto)
        return self._repository.create(record)
    def get_employee_breaks(self, record_id: int) -> Optional[EmployeeBreaksResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeBreaksResponseDTO.from_employee_breaks(record)
    def get_all_employee_breaks(self) -> List[EmployeeBreaksResponseDTO]:
        return [EmployeeBreaksResponseDTO.from_employee_breaks(record) for record in self._repository.get_all()]
    def update_employee_breaks(self, dto: EmployeeBreaksUpdateDTO) -> bool:
        record = EmployeeBreaks(
            break_id=dto.break_id,
            timesheet_id=dto.timesheet_id,
            schedule_break_id=dto.schedule_break_id,
            break_start=dto.break_start,
            break_end=dto.break_end,
            break_minutes=dto.break_minutes,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('timesheet_id', 'break_start', 'is_paid'))
        return self._repository.update(record)

    def delete_employee_breaks(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
