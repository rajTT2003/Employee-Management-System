from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.EmployeeDeductions import EmployeeDeductions
from src.repository.hr.employeeDeductions_repository import EmployeeDeductionsRepository
from src.dto.hr.EmployeeDeductions_dto import (
    EmployeeDeductionsCreateDTO,
    EmployeeDeductionsUpdateDTO,
    EmployeeDeductionsResponseDTO
)


class EmployeeDeductionsService:
    def __init__(self, repository: EmployeeDeductionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeedeductions_data(dto: EmployeeDeductionsCreateDTO) -> EmployeeDeductions:
        record = EmployeeDeductions(
            employee_id=dto.employee_id,
            deduction_type_id=dto.deduction_type_id,
            amount_or_rate=dto.amount_or_rate,
            frequency=dto.frequency,
            start_date=dto.start_date,
            end_date=dto.end_date,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('employee_id', 'deduction_type_id', 'amount_or_rate', 'frequency', 'start_date', 'is_active'), lengths={'frequency': 30}, minimums={'amount_or_rate': 0.0})
        return record

    def create_employee_deductions(self, dto: EmployeeDeductionsCreateDTO) -> int:
        record = self._validate_employeedeductions_data(dto)
        return self._repository.create(record)
    def get_employee_deductions(self, record_id: int) -> Optional[EmployeeDeductionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeDeductionsResponseDTO.from_employee_deductions(record)
    def get_all_employee_deductions(self) -> List[EmployeeDeductionsResponseDTO]:
        return [EmployeeDeductionsResponseDTO.from_employee_deductions(record) for record in self._repository.get_all()]
    def update_employee_deductions(self, dto: EmployeeDeductionsUpdateDTO) -> bool:
        record = EmployeeDeductions(
            employee_deduction_id=dto.employee_deduction_id,
            employee_id=dto.employee_id,
            deduction_type_id=dto.deduction_type_id,
            amount_or_rate=dto.amount_or_rate,
            frequency=dto.frequency,
            start_date=dto.start_date,
            end_date=dto.end_date,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('employee_id', 'deduction_type_id', 'amount_or_rate', 'frequency', 'start_date', 'is_active'), lengths={'frequency': 30}, minimums={'amount_or_rate': 0.0})
        return self._repository.update(record)

    def delete_employee_deductions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
