from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.PayFrequencies import PayFrequencies
from src.repository.config.payFrequencies_repository import PayFrequenciesRepository
from src.dto.config.PayFrequencies_dto import (
    PayFrequenciesCreateDTO,
    PayFrequenciesUpdateDTO,
    PayFrequenciesResponseDTO
)


class PayFrequenciesService:
    def __init__(self, repository: PayFrequenciesRepository):
        self._repository = repository

    @staticmethod
    def _validate_payfrequencies_data(dto: PayFrequenciesCreateDTO) -> PayFrequencies:
        record = PayFrequencies(
            frequency_name=dto.frequency_name,
            periods_per_year=dto.periods_per_year
        )
        validate_record(record, required_fields=('frequency_name', 'periods_per_year'), lengths={'frequency_name': 50}, minimums={'periods_per_year': 0.0})
        return record

    def create_pay_frequencies(self, dto: PayFrequenciesCreateDTO) -> int:
        record = self._validate_payfrequencies_data(dto)
        return self._repository.create(record)
    def get_pay_frequencies(self, record_id: int) -> Optional[PayFrequenciesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayFrequenciesResponseDTO.from_pay_frequencies(record)
    def get_all_pay_frequencies(self) -> List[PayFrequenciesResponseDTO]:
        return [PayFrequenciesResponseDTO.from_pay_frequencies(record) for record in self._repository.get_all()]
    def update_pay_frequencies(self, dto: PayFrequenciesUpdateDTO) -> bool:
        record = PayFrequencies(
            pay_frequency_id=dto.pay_frequency_id,
            frequency_name=dto.frequency_name,
            periods_per_year=dto.periods_per_year
        )
        validate_record(record, required_fields=('frequency_name', 'periods_per_year'), lengths={'frequency_name': 50}, minimums={'periods_per_year': 0.0})
        return self._repository.update(record)

    def delete_pay_frequencies(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
