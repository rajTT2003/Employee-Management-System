from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.Roles import Roles
from src.repository.security.roles_repository import RolesRepository
from src.dto.security.Roles_dto import (
    RolesCreateDTO,
    RolesUpdateDTO,
    RolesResponseDTO
)


class RolesService:
    def __init__(self, repository: RolesRepository):
        self._repository = repository

    @staticmethod
    def _validate_roles_data(dto: RolesCreateDTO) -> Roles:
        record = Roles(
            role_name=dto.role_name,
            description=dto.description
        )
        validate_record(record, required_fields=('role_name'), lengths={'description': 250, 'role_name': 50})
        return record

    def create_roles(self, dto: RolesCreateDTO) -> int:
        record = self._validate_roles_data(dto)
        return self._repository.create(record)
    def get_roles(self, record_id: int) -> Optional[RolesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return RolesResponseDTO.from_roles(record)
    def get_all_roles(self) -> List[RolesResponseDTO]:
        return [RolesResponseDTO.from_roles(record) for record in self._repository.get_all()]
    def update_roles(self, dto: RolesUpdateDTO) -> bool:
        record = Roles(
            role_id=dto.role_id,
            role_name=dto.role_name,
            description=dto.description
        )
        validate_record(record, required_fields=('role_name'), lengths={'description': 250, 'role_name': 50})
        return self._repository.update(record)

    def delete_roles(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
