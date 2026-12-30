from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.DeductionTypes import DeductionTypes
from src.repository.config.deductionTypes_repository import DeductionTypesRepository
from src.dto.config.DeductionTypes_dto import (
    DeductionTypesCreateDTO,
    DeductionTypesUpdateDTO,
    DeductionTypesResponseDTO
)


class DeductionTypesService:
    def __init__(self, repository: DeductionTypesRepository):
        self._repository = repository

    @staticmethod
    def _validate_deductiontypes_data(dto: DeductionTypesCreateDTO) -> DeductionTypes:
        record = DeductionTypes(
            company_id=dto.company_id,
            deduction_name=dto.deduction_name,
            calculation_type=dto.calculation_type,
            is_pre_tax=dto.is_pre_tax,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'deduction_name', 'calculation_type', 'is_pre_tax', 'is_active'), enums={'calculation_type': {'FIXED', 'FORMULA', 'PERCENTAGE'}}, lengths={'calculation_type': 30, 'deduction_name': 100}, minimums={'company_id': 1})
        return record

    def create_deduction_types(self, dto: DeductionTypesCreateDTO) -> int:
        record = self._validate_deductiontypes_data(dto)
        return self._repository.create(record)
    def get_deduction_types(self, record_id: int) -> Optional[DeductionTypesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return DeductionTypesResponseDTO.from_deduction_types(record)
    def get_all_deduction_types(self) -> List[DeductionTypesResponseDTO]:
        return [DeductionTypesResponseDTO.from_deduction_types(record) for record in self._repository.get_all()]
    def update_deduction_types(self, dto: DeductionTypesUpdateDTO) -> bool:
        record = DeductionTypes(
            deduction_type_id=dto.deduction_type_id,
            company_id=dto.company_id,
            deduction_name=dto.deduction_name,
            calculation_type=dto.calculation_type,
            is_pre_tax=dto.is_pre_tax,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'deduction_name', 'calculation_type', 'is_pre_tax', 'is_active'), enums={'calculation_type': {'FIXED', 'FORMULA', 'PERCENTAGE'}}, lengths={'calculation_type': 30, 'deduction_name': 100}, minimums={'company_id': 1})
        return self._repository.update(record)

    def delete_deduction_types(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
