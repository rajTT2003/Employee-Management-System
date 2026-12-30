from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.EmployeeLeaves import EmployeeLeaves
from src.repository.attendance.employeeLeaves_repository import EmployeeLeavesRepository
from src.dto.attendance.EmployeeLeaves_dto import (
    EmployeeLeavesCreateDTO,
    EmployeeLeavesUpdateDTO,
    EmployeeLeavesResponseDTO
)


class EmployeeLeavesService:
    def __init__(self, repository: EmployeeLeavesRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeeleaves_data(dto: EmployeeLeavesCreateDTO) -> EmployeeLeaves:
        record = EmployeeLeaves(
            employee_id=dto.employee_id,
            leave_type_id=dto.leave_type_id,
            start_date=dto.start_date,
            end_date=dto.end_date,
            status=dto.status,
            approved_by=dto.approved_by,
            approved_at=dto.approved_at,
            reason=dto.reason
        )
        validate_record(record, required_fields=('employee_id', 'leave_type_id', 'start_date', 'end_date', 'status'), enums={'status': {'APPROVED', 'CANCELLED', 'PENDING', 'REJECTED'}}, lengths={'reason': 500, 'status': 30})
        return record

    def create_employee_leaves(self, dto: EmployeeLeavesCreateDTO) -> int:
        record = self._validate_employeeleaves_data(dto)
        return self._repository.create(record)

    def approve_leave(self, employee_leave_id: int, approved_by: int) -> bool:
        leave = self._repository.get_by_id(employee_leave_id)
        if leave is None:
            return False

        from datetime import datetime
        leave.status = 'APPROVED'
        leave.approved_by = approved_by
        leave.approved_at = datetime.utcnow()
        return self._repository.update(leave)

    def reject_leave(self, employee_leave_id: int, approved_by: int) -> bool:
        leave = self._repository.get_by_id(employee_leave_id)
        if leave is None:
            return False

        from datetime import datetime
        leave.status = 'REJECTED'
        leave.approved_by = approved_by
        leave.approved_at = datetime.utcnow()
        return self._repository.update(leave)
    def get_employee_leaves(self, record_id: int) -> Optional[EmployeeLeavesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeLeavesResponseDTO.from_employee_leaves(record)
    def get_all_employee_leaves(self) -> List[EmployeeLeavesResponseDTO]:
        return [EmployeeLeavesResponseDTO.from_employee_leaves(record) for record in self._repository.get_all()]
    def update_employee_leaves(self, dto: EmployeeLeavesUpdateDTO) -> bool:
        record = EmployeeLeaves(
            employee_leave_id=dto.employee_leave_id,
            employee_id=dto.employee_id,
            leave_type_id=dto.leave_type_id,
            start_date=dto.start_date,
            end_date=dto.end_date,
            status=dto.status,
            approved_by=dto.approved_by,
            approved_at=dto.approved_at,
            reason=dto.reason
        )
        validate_record(record, required_fields=('employee_id', 'leave_type_id', 'start_date', 'end_date', 'status'), enums={'status': {'APPROVED', 'CANCELLED', 'PENDING', 'REJECTED'}}, lengths={'reason': 500, 'status': 30})
        return self._repository.update(record)

    def delete_employee_leaves(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
