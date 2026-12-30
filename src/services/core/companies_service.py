from typing import List, Optional

from src.services.validation import validate_record

from src.models.core.Companies import Companies
from src.repository.core.companies_repository import CompaniesRepository
from src.dto.core.Companies_dto import (
    CompaniesCreateDTO,
    CompaniesUpdateDTO,
    CompaniesResponseDTO
)


class CompaniesService:
    def __init__(self, repository: CompaniesRepository):
        self._repository = repository

    @staticmethod
    def _validate_companies_data(dto: CompaniesCreateDTO) -> Companies:
        record = Companies(
            company_name=dto.company_name,
            registration_number=dto.registration_number,
            currency_code=dto.currency_code
        )
        validate_record(record, required_fields=('company_name', 'currency_code'), lengths={'company_name': 150, 'currency_code': 3, 'registration_number': 100})
        return record

    def create_companies(self, dto: CompaniesCreateDTO) -> int:
        record = self._validate_companies_data(dto)
        return self._repository.create(record)
    def get_companies(self, record_id: int) -> Optional[CompaniesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return CompaniesResponseDTO.from_companies(record)
    def get_all_companies(self) -> List[CompaniesResponseDTO]:
        return [CompaniesResponseDTO.from_companies(record) for record in self._repository.get_all()]
    def update_companies(self, dto: CompaniesUpdateDTO) -> bool:
        record = Companies(
            company_id=dto.company_id,
            company_name=dto.company_name,
            registration_number=dto.registration_number,
            currency_code=dto.currency_code
        )
        validate_record(record, required_fields=('company_name', 'currency_code'), lengths={'company_name': 150, 'currency_code': 3, 'registration_number': 100})
        return self._repository.update(record)

    def delete_companies(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
