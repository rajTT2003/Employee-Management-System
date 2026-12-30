from typing import List, Optional

from src.services.validation import validate_record

from src.models.core.Countries import Countries
from src.repository.core.countries_repository import CountriesRepository
from src.dto.core.Countries_dto import (
    CountriesCreateDTO,
    CountriesUpdateDTO,
    CountriesResponseDTO
)


class CountriesService:
    def __init__(self, repository: CountriesRepository):
        self._repository = repository

    @staticmethod
    def _validate_countries_data(dto: CountriesCreateDTO) -> Countries:
        record = Countries(
            country_code=dto.country_code,
            country_name=dto.country_name,
            currency_code=dto.currency_code
        )
        validate_record(record, required_fields=('country_code', 'country_name', 'currency_code'), lengths={'country_code': 2, 'country_name': 100, 'currency_code': 3})
        return record

    def create_countries(self, dto: CountriesCreateDTO) -> int:
        record = self._validate_countries_data(dto)
        return self._repository.create(record)
    def get_countries(self, record_id: int) -> Optional[CountriesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return CountriesResponseDTO.from_countries(record)
    def get_all_countries(self) -> List[CountriesResponseDTO]:
        return [CountriesResponseDTO.from_countries(record) for record in self._repository.get_all()]
    def update_countries(self, dto: CountriesUpdateDTO) -> bool:
        record = Countries(
            country_code=dto.country_code,
            country_name=dto.country_name,
            currency_code=dto.currency_code
        )
        validate_record(record, required_fields=('country_code', 'country_name', 'currency_code'), lengths={'country_code': 2, 'country_name': 100, 'currency_code': 3})
        return self._repository.update(record)

    def delete_countries(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
