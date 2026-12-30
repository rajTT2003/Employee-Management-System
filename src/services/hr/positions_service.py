from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.Positions import Positions
from src.repository.hr.positions_repository import PositionsRepository
from src.dto.hr.Positions_dto import (
    PositionsCreateDTO,
    PositionsUpdateDTO,
    PositionsResponseDTO
)


class PositionsService:
    def __init__(self, repository: PositionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_positions_data(dto: PositionsCreateDTO) -> Positions:
        record = Positions(
            company_id=dto.company_id,
            position_name=dto.position_name
        )
        validate_record(record, required_fields=('company_id', 'position_name'), lengths={'position_name': 100})
        return record

    def create_positions(self, dto: PositionsCreateDTO) -> int:
        record = self._validate_positions_data(dto)
        return self._repository.create(record)
    def get_positions(self, record_id: int) -> Optional[PositionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PositionsResponseDTO.from_positions(record)
    def get_all_positions(self) -> List[PositionsResponseDTO]:
        return [PositionsResponseDTO.from_positions(record) for record in self._repository.get_all()]
    def update_positions(self, dto: PositionsUpdateDTO) -> bool:
        record = Positions(
            position_id=dto.position_id,
            company_id=dto.company_id,
            position_name=dto.position_name
        )
        validate_record(record, required_fields=('company_id', 'position_name'), lengths={'position_name': 100})
        return self._repository.update(record)

    def delete_positions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
