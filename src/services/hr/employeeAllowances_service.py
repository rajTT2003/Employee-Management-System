from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.EmployeeAllowances import EmployeeAllowances
from src.repository.hr.employeeAllowances_repository import EmployeeAllowancesRepository
from src.dto.hr.EmployeeAllowances_dto import (
    EmployeeAllowancesCreateDTO,
    EmployeeAllowancesUpdateDTO,
    EmployeeAllowancesResponseDTO
)


class EmployeeAllowancesService:
    def __init__(self, repository: EmployeeAllowancesRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeeallowances_data(dto: EmployeeAllowancesCreateDTO) -> EmployeeAllowances:
        record = EmployeeAllowances(
            employee_id=dto.employee_id,
            earning_type_id=dto.earning_type_id,
            amount=dto.amount,
            frequency=dto.frequency,
            start_date=dto.start_date,
            end_date=dto.end_date,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('employee_id', 'earning_type_id', 'amount', 'frequency', 'start_date', 'is_active'), lengths={'frequency': 30}, minimums={'amount': 0.0})
        return record

    def create_employee_allowances(self, dto: EmployeeAllowancesCreateDTO) -> int:
        record = self._validate_employeeallowances_data(dto)
        return self._repository.create(record)
    def get_employee_allowances(self, record_id: int) -> Optional[EmployeeAllowancesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeAllowancesResponseDTO.from_employee_allowances(record)
    def get_all_employee_allowances(self) -> List[EmployeeAllowancesResponseDTO]:
        return [EmployeeAllowancesResponseDTO.from_employee_allowances(record) for record in self._repository.get_all()]
    def update_employee_allowances(self, dto: EmployeeAllowancesUpdateDTO) -> bool:
        record = EmployeeAllowances(
            employee_allowance_id=dto.employee_allowance_id,
            employee_id=dto.employee_id,
            earning_type_id=dto.earning_type_id,
            amount=dto.amount,
            frequency=dto.frequency,
            start_date=dto.start_date,
            end_date=dto.end_date,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('employee_id', 'earning_type_id', 'amount', 'frequency', 'start_date', 'is_active'), lengths={'frequency': 30}, minimums={'amount': 0.0})
        return self._repository.update(record)

    def delete_employee_allowances(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
