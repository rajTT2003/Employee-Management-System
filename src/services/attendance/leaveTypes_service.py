from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.LeaveTypes import LeaveTypes
from src.repository.attendance.leaveTypes_repository import LeaveTypesRepository
from src.dto.attendance.LeaveTypes_dto import (
    LeaveTypesCreateDTO,
    LeaveTypesUpdateDTO,
    LeaveTypesResponseDTO
)


class LeaveTypesService:
    def __init__(self, repository: LeaveTypesRepository):
        self._repository = repository

    @staticmethod
    def _validate_leavetypes_data(dto: LeaveTypesCreateDTO) -> LeaveTypes:
        record = LeaveTypes(
            company_id=dto.company_id,
            leave_name=dto.leave_name,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('company_id', 'leave_name', 'is_paid'), lengths={'leave_name': 100})
        return record

    def create_leave_types(self, dto: LeaveTypesCreateDTO) -> int:
        record = self._validate_leavetypes_data(dto)
        return self._repository.create(record)
    def get_leave_types(self, record_id: int) -> Optional[LeaveTypesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return LeaveTypesResponseDTO.from_leave_types(record)
    def get_all_leave_types(self) -> List[LeaveTypesResponseDTO]:
        return [LeaveTypesResponseDTO.from_leave_types(record) for record in self._repository.get_all()]
    def update_leave_types(self, dto: LeaveTypesUpdateDTO) -> bool:
        record = LeaveTypes(
            leave_type_id=dto.leave_type_id,
            company_id=dto.company_id,
            leave_name=dto.leave_name,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('company_id', 'leave_name', 'is_paid'), lengths={'leave_name': 100})
        return self._repository.update(record)

    def delete_leave_types(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
