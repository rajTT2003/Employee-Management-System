from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.RolePermissions import RolePermissions
from src.repository.security.rolePermissions_repository import RolePermissionsRepository
from src.dto.security.RolePermissions_dto import (
    RolePermissionsCreateDTO,
    RolePermissionsUpdateDTO,
    RolePermissionsResponseDTO
)


class RolePermissionsService:
    def __init__(self, repository: RolePermissionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_rolepermissions_data(dto: RolePermissionsCreateDTO) -> RolePermissions:
        record = RolePermissions(
            role_id=dto.role_id,
            permission_id=dto.permission_id
        )
        validate_record(record, required_fields=('role_id', 'permission_id'))
        return record

    def create_role_permissions(self, dto: RolePermissionsCreateDTO) -> int:
        record = self._validate_rolepermissions_data(dto)
        return self._repository.create(record)
    def get_role_permissions(self, record_id: int) -> Optional[RolePermissionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return RolePermissionsResponseDTO.from_role_permissions(record)
    def get_all_role_permissions(self) -> List[RolePermissionsResponseDTO]:
        return [RolePermissionsResponseDTO.from_role_permissions(record) for record in self._repository.get_all()]
    def update_role_permissions(self, dto: RolePermissionsUpdateDTO) -> bool:
        record = RolePermissions(
            role_permission_id=dto.role_permission_id,
            role_id=dto.role_id,
            permission_id=dto.permission_id
        )
        validate_record(record, required_fields=('role_id', 'permission_id'))
        return self._repository.update(record)

    def delete_role_permissions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
