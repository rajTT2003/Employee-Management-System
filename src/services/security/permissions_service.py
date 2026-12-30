from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.Permissions import Permissions
from src.repository.security.permissions_repository import PermissionsRepository
from src.dto.security.Permissions_dto import (
    PermissionsCreateDTO,
    PermissionsUpdateDTO,
    PermissionsResponseDTO
)


class PermissionsService:
    def __init__(self, repository: PermissionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_permissions_data(dto: PermissionsCreateDTO) -> Permissions:
        record = Permissions(
            permission_name=dto.permission_name,
            description=dto.description
        )
        validate_record(record, required_fields=('permission_name'), lengths={'description': 250, 'permission_name': 100})
        return record

    def create_permissions(self, dto: PermissionsCreateDTO) -> int:
        record = self._validate_permissions_data(dto)
        return self._repository.create(record)
    def get_permissions(self, record_id: int) -> Optional[PermissionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PermissionsResponseDTO.from_permissions(record)
    def get_all_permissions(self) -> List[PermissionsResponseDTO]:
        return [PermissionsResponseDTO.from_permissions(record) for record in self._repository.get_all()]
    def update_permissions(self, dto: PermissionsUpdateDTO) -> bool:
        record = Permissions(
            permission_id=dto.permission_id,
            permission_name=dto.permission_name,
            description=dto.description
        )
        validate_record(record, required_fields=('permission_name'), lengths={'description': 250, 'permission_name': 100})
        return self._repository.update(record)

    def delete_permissions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
