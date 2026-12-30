from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.EarningTypes import EarningTypes
from src.repository.config.earningTypes_repository import EarningTypesRepository
from src.dto.config.EarningTypes_dto import (
    EarningTypesCreateDTO,
    EarningTypesUpdateDTO,
    EarningTypesResponseDTO
)


class EarningTypesService:
    def __init__(self, repository: EarningTypesRepository):
        self._repository = repository

    @staticmethod
    def _validate_earningtypes_data(dto: EarningTypesCreateDTO) -> EarningTypes:
        record = EarningTypes(
            company_id=dto.company_id,
            earning_name=dto.earning_name,
            rate_multiplier=dto.rate_multiplier,
            is_taxable=dto.is_taxable,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'earning_name', 'rate_multiplier', 'is_taxable', 'is_active'), lengths={'earning_name': 100}, minimums={'company_id': 1, 'rate_multiplier': 0.0})
        return record

    def create_earning_types(self, dto: EarningTypesCreateDTO) -> int:
        record = self._validate_earningtypes_data(dto)
        return self._repository.create(record)
    def get_earning_types(self, record_id: int) -> Optional[EarningTypesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EarningTypesResponseDTO.from_earning_types(record)
    def get_all_earning_types(self) -> List[EarningTypesResponseDTO]:
        return [EarningTypesResponseDTO.from_earning_types(record) for record in self._repository.get_all()]
    def update_earning_types(self, dto: EarningTypesUpdateDTO) -> bool:
        record = EarningTypes(
            earning_type_id=dto.earning_type_id,
            company_id=dto.company_id,
            earning_name=dto.earning_name,
            rate_multiplier=dto.rate_multiplier,
            is_taxable=dto.is_taxable,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'earning_name', 'rate_multiplier', 'is_taxable', 'is_active'), lengths={'earning_name': 100}, minimums={'company_id': 1, 'rate_multiplier': 0.0})
        return self._repository.update(record)

    def delete_earning_types(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
