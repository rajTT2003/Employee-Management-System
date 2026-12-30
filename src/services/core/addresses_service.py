from typing import List, Optional

from src.services.validation import validate_record

from src.models.core.Addresses import Addresses
from src.repository.core.addresses_repository import AddressesRepository
from src.dto.core.Addresses_dto import (
    AddressesCreateDTO,
    AddressesUpdateDTO,
    AddressesResponseDTO
)


class AddressesService:
    def __init__(self, repository: AddressesRepository):
        self._repository = repository

    @staticmethod
    def _validate_addresses_data(dto: AddressesCreateDTO) -> Addresses:
        record = Addresses(
            country_code=dto.country_code,
            street_address=dto.street_address,
            city=dto.city,
            parish=dto.parish,
            postal_code=dto.postal_code
        )
        validate_record(record, required_fields=('country_code', 'street_address'), lengths={'city': 100, 'country_code': 2, 'parish': 100, 'postal_code': 20, 'street_address': 200})
        return record

    def create_addresses(self, dto: AddressesCreateDTO) -> int:
        record = self._validate_addresses_data(dto)
        return self._repository.create(record)
    def get_addresses(self, record_id: int) -> Optional[AddressesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return AddressesResponseDTO.from_addresses(record)
    def get_all_addresses(self) -> List[AddressesResponseDTO]:
        return [AddressesResponseDTO.from_addresses(record) for record in self._repository.get_all()]
    def update_addresses(self, dto: AddressesUpdateDTO) -> bool:
        record = Addresses(
            address_id=dto.address_id,
            country_code=dto.country_code,
            street_address=dto.street_address,
            city=dto.city,
            parish=dto.parish,
            postal_code=dto.postal_code
        )
        validate_record(record, required_fields=('country_code', 'street_address'), lengths={'city': 100, 'country_code': 2, 'parish': 100, 'postal_code': 20, 'street_address': 200})
        return self._repository.update(record)

    def delete_addresses(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
