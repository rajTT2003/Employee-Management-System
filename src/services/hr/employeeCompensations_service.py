from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.EmployeeCompensations import EmployeeCompensations
from src.repository.hr.employeeCompensations_repository import EmployeeCompensationsRepository
from src.dto.hr.EmployeeCompensations_dto import (
    EmployeeCompensationsCreateDTO,
    EmployeeCompensationsUpdateDTO,
    EmployeeCompensationsResponseDTO
)


class EmployeeCompensationsService:
    def __init__(self, repository: EmployeeCompensationsRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeecompensations_data(dto: EmployeeCompensationsCreateDTO) -> EmployeeCompensations:
        record = EmployeeCompensations(
            employee_id=dto.employee_id,
            pay_type=dto.pay_type,
            base_rate=dto.base_rate,
            pay_frequency_id=dto.pay_frequency_id,
            effective_from=dto.effective_from,
            currency_code=dto.currency_code,
            effective_to=dto.effective_to
        )
        validate_record(record, required_fields=('employee_id', 'pay_type', 'base_rate', 'pay_frequency_id', 'effective_from', 'currency_code'), enums={'pay_type': {'CONTRACT', 'DAILY', 'HOURLY', 'SALARY'}}, lengths={'currency_code': 3, 'pay_type': 30}, minimums={'base_rate': 0.0})
        return record

    def create_employee_compensations(self, dto: EmployeeCompensationsCreateDTO) -> int:
        record = self._validate_employeecompensations_data(dto)
        return self._repository.create(record)

    def get_history_for_employee(self, employee_id: int):
        return self._repository.get_history_for_employee(employee_id)
    def get_employee_compensations(self, record_id: int) -> Optional[EmployeeCompensationsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeCompensationsResponseDTO.from_employee_compensations(record)
    def get_all_employee_compensations(self) -> List[EmployeeCompensationsResponseDTO]:
        return [EmployeeCompensationsResponseDTO.from_employee_compensations(record) for record in self._repository.get_all()]
    def update_employee_compensations(self, dto: EmployeeCompensationsUpdateDTO) -> bool:
        record = EmployeeCompensations(
            compensation_id=dto.compensation_id,
            employee_id=dto.employee_id,
            pay_type=dto.pay_type,
            base_rate=dto.base_rate,
            pay_frequency_id=dto.pay_frequency_id,
            currency_code=dto.currency_code,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to
        )
        validate_record(record, required_fields=('employee_id', 'pay_type', 'base_rate', 'pay_frequency_id', 'effective_from', 'currency_code'), enums={'pay_type': {'CONTRACT', 'DAILY', 'HOURLY', 'SALARY'}}, lengths={'currency_code': 3, 'pay_type': 30}, minimums={'base_rate': 0.0})
        return self._repository.update(record)

    def delete_employee_compensations(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
