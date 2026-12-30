from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.TaxBrackets import TaxBrackets
from src.repository.config.taxBrackets_repository import TaxBracketsRepository
from src.dto.config.TaxBrackets_dto import (
    TaxBracketsCreateDTO,
    TaxBracketsUpdateDTO,
    TaxBracketsResponseDTO
)


class TaxBracketsService:
    def __init__(self, repository: TaxBracketsRepository):
        self._repository = repository

    @staticmethod
    def _validate_taxbrackets_data(dto: TaxBracketsCreateDTO) -> TaxBrackets:
        record = TaxBrackets(
            tax_rule_id=dto.tax_rule_id,
            lower_limit=dto.lower_limit,
            rate_percent=dto.rate_percent,
            upper_limit=dto.upper_limit
        )
        validate_record(record, required_fields=('tax_rule_id', 'lower_limit', 'rate_percent'), minimums={'lower_limit': 0.0, 'rate_percent': 0.0}, maximums={'rate_percent': 100.0})
        return record

    def create_tax_brackets(self, dto: TaxBracketsCreateDTO) -> int:
        record = self._validate_taxbrackets_data(dto)
        return self._repository.create(record)
    def get_tax_brackets(self, record_id: int) -> Optional[TaxBracketsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return TaxBracketsResponseDTO.from_tax_brackets(record)
    def get_all_tax_brackets(self) -> List[TaxBracketsResponseDTO]:
        return [TaxBracketsResponseDTO.from_tax_brackets(record) for record in self._repository.get_all()]
    def update_tax_brackets(self, dto: TaxBracketsUpdateDTO) -> bool:
        record = TaxBrackets(
            tax_bracket_id=dto.tax_bracket_id,
            tax_rule_id=dto.tax_rule_id,
            lower_limit=dto.lower_limit,
            upper_limit=dto.upper_limit,
            rate_percent=dto.rate_percent
        )
        validate_record(record, required_fields=('tax_rule_id', 'lower_limit', 'rate_percent'), minimums={'lower_limit': 0.0, 'rate_percent': 0.0}, maximums={'rate_percent': 100.0})
        return self._repository.update(record)

    def delete_tax_brackets(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
