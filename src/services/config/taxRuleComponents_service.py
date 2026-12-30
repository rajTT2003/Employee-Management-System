from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.TaxRuleComponents import TaxRuleComponents
from src.repository.config.taxRuleComponents_repository import TaxRuleComponentsRepository
from src.dto.config.TaxRuleComponents_dto import (
    TaxRuleComponentsCreateDTO,
    TaxRuleComponentsUpdateDTO,
    TaxRuleComponentsResponseDTO
)


class TaxRuleComponentsService:
    def __init__(self, repository: TaxRuleComponentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_taxrulecomponents_data(dto: TaxRuleComponentsCreateDTO) -> TaxRuleComponents:
        record = TaxRuleComponents(
            tax_rule_id=dto.tax_rule_id,
            component_name=dto.component_name,
            calculation_type=dto.calculation_type,
            calculation_basis=dto.calculation_basis,
            rate_percent=dto.rate_percent,
            annual_threshold=dto.annual_threshold,
            annual_cap=dto.annual_cap
        )
        validate_record(record, required_fields=('tax_rule_id', 'component_name', 'calculation_type', 'calculation_basis'), enums={'calculation_type': {'BRACKET', 'FIXED', 'FORMULA', 'PERCENTAGE'}}, lengths={'calculation_basis': 50, 'calculation_type': 30, 'component_name': 100}, minimums={'annual_cap': 0.0, 'annual_threshold': 0.0, 'rate_percent': 0.0}, maximums={'rate_percent': 100.0})
        return record

    def create_tax_rule_components(self, dto: TaxRuleComponentsCreateDTO) -> int:
        record = self._validate_taxrulecomponents_data(dto)
        return self._repository.create(record)
    def get_tax_rule_components(self, record_id: int) -> Optional[TaxRuleComponentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return TaxRuleComponentsResponseDTO.from_tax_rule_components(record)
    def get_all_tax_rule_components(self) -> List[TaxRuleComponentsResponseDTO]:
        return [TaxRuleComponentsResponseDTO.from_tax_rule_components(record) for record in self._repository.get_all()]
    def update_tax_rule_components(self, dto: TaxRuleComponentsUpdateDTO) -> bool:
        record = TaxRuleComponents(
            component_id=dto.component_id,
            tax_rule_id=dto.tax_rule_id,
            component_name=dto.component_name,
            calculation_type=dto.calculation_type,
            calculation_basis=dto.calculation_basis,
            rate_percent=dto.rate_percent,
            annual_threshold=dto.annual_threshold,
            annual_cap=dto.annual_cap
        )
        validate_record(record, required_fields=('tax_rule_id', 'component_name', 'calculation_type', 'calculation_basis'), enums={'calculation_type': {'BRACKET', 'FIXED', 'FORMULA', 'PERCENTAGE'}}, lengths={'calculation_basis': 50, 'calculation_type': 30, 'component_name': 100}, minimums={'annual_cap': 0.0, 'annual_threshold': 0.0, 'rate_percent': 0.0}, maximums={'rate_percent': 100.0})
        return self._repository.update(record)

    def delete_tax_rule_components(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
