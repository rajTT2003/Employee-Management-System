from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.TaxRules import TaxRules
from src.repository.config.taxRules_repository import TaxRulesRepository
from src.dto.config.TaxRules_dto import (
    TaxRulesCreateDTO,
    TaxRulesUpdateDTO,
    TaxRulesResponseDTO
)


class TaxRulesService:
    def __init__(self, repository: TaxRulesRepository):
        self._repository = repository

    @staticmethod
    def _validate_taxrules_data(dto: TaxRulesCreateDTO) -> TaxRules:
        record = TaxRules(
            country_code=dto.country_code,
            tax_name=dto.tax_name,
            tax_type=dto.tax_type,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('country_code', 'tax_name', 'tax_type', 'effective_from', 'is_active'), lengths={'country_code': 2, 'tax_name': 100, 'tax_type': 30})
        return record

    def create_tax_rules(self, dto: TaxRulesCreateDTO) -> int:
        record = self._validate_taxrules_data(dto)
        return self._repository.create(record)
    def get_tax_rules(self, record_id: int) -> Optional[TaxRulesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return TaxRulesResponseDTO.from_tax_rules(record)
    def get_all_tax_rules(self) -> List[TaxRulesResponseDTO]:
        return [TaxRulesResponseDTO.from_tax_rules(record) for record in self._repository.get_all()]
    def update_tax_rules(self, dto: TaxRulesUpdateDTO) -> bool:
        record = TaxRules(
            tax_rule_id=dto.tax_rule_id,
            country_code=dto.country_code,
            tax_name=dto.tax_name,
            tax_type=dto.tax_type,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('country_code', 'tax_name', 'tax_type', 'effective_from', 'is_active'), lengths={'country_code': 2, 'tax_name': 100, 'tax_type': 30})
        return self._repository.update(record)

    def delete_tax_rules(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
