from typing import List, Optional

from src.services.validation import validate_record

from src.models.core.Branches import Branches
from src.repository.core.branches_repository import BranchesRepository
from src.dto.core.Branches_dto import (
    BranchesCreateDTO,
    BranchesUpdateDTO,
    BranchesResponseDTO
)


class BranchesService:
    def __init__(self, repository: BranchesRepository):
        self._repository = repository

    @staticmethod
    def _validate_branches_data(dto: BranchesCreateDTO) -> Branches:
        record = Branches(
            company_id=dto.company_id,
            branch_name=dto.branch_name,
            address_id=dto.address_id,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'branch_name', 'is_active'), lengths={'branch_name': 150})
        return record

    def create_branches(self, dto: BranchesCreateDTO) -> int:
        record = self._validate_branches_data(dto)
        return self._repository.create(record)
    def get_branches(self, record_id: int) -> Optional[BranchesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return BranchesResponseDTO.from_branches(record)
    def get_all_branches(self) -> List[BranchesResponseDTO]:
        return [BranchesResponseDTO.from_branches(record) for record in self._repository.get_all()]
    def update_branches(self, dto: BranchesUpdateDTO) -> bool:
        record = Branches(
            branch_id=dto.branch_id,
            company_id=dto.company_id,
            address_id=dto.address_id,
            branch_name=dto.branch_name,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'branch_name', 'is_active'), lengths={'branch_name': 150})
        return self._repository.update(record)

    def delete_branches(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
