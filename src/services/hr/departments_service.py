from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.Departments import Departments
from src.repository.hr.departments_repository import DepartmentsRepository
from src.dto.hr.Departments_dto import (
    DepartmentsCreateDTO,
    DepartmentsUpdateDTO,
    DepartmentsResponseDTO
)


class DepartmentsService:
    def __init__(self, repository: DepartmentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_departments_data(dto: DepartmentsCreateDTO) -> Departments:
        record = Departments(
            company_id=dto.company_id,
            department_name=dto.department_name
        )
        validate_record(record, required_fields=('company_id', 'department_name'), lengths={'department_name': 100})
        return record

    def create_departments(self, dto: DepartmentsCreateDTO) -> int:
        record = self._validate_departments_data(dto)
        return self._repository.create(record)
    def get_departments(self, record_id: int) -> Optional[DepartmentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return DepartmentsResponseDTO.from_departments(record)
    def get_all_departments(self) -> List[DepartmentsResponseDTO]:
        return [DepartmentsResponseDTO.from_departments(record) for record in self._repository.get_all()]
    def update_departments(self, dto: DepartmentsUpdateDTO) -> bool:
        record = Departments(
            department_id=dto.department_id,
            company_id=dto.company_id,
            department_name=dto.department_name
        )
        validate_record(record, required_fields=('company_id', 'department_name'), lengths={'department_name': 100})
        return self._repository.update(record)

    def delete_departments(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
