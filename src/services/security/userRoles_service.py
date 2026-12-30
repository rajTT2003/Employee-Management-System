from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.UserRoles import UserRoles
from src.repository.security.userRoles_repository import UserRolesRepository
from src.dto.security.UserRoles_dto import (
    UserRolesCreateDTO,
    UserRolesUpdateDTO,
    UserRolesResponseDTO
)


class UserRolesService:
    def __init__(self, repository: UserRolesRepository):
        self._repository = repository

    @staticmethod
    def _validate_userroles_data(dto: UserRolesCreateDTO) -> UserRoles:
        record = UserRoles(
            user_id=dto.user_id,
            role_id=dto.role_id
        )
        validate_record(record, required_fields=('user_id', 'role_id'))
        return record

    def create_user_roles(self, dto: UserRolesCreateDTO) -> int:
        record = self._validate_userroles_data(dto)
        return self._repository.create(record)
    def get_user_roles(self, record_id: int) -> Optional[UserRolesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return UserRolesResponseDTO.from_user_roles(record)
    def get_all_user_roles(self) -> List[UserRolesResponseDTO]:
        return [UserRolesResponseDTO.from_user_roles(record) for record in self._repository.get_all()]
    def update_user_roles(self, dto: UserRolesUpdateDTO) -> bool:
        record = UserRoles(
            user_role_id=dto.user_role_id,
            user_id=dto.user_id,
            role_id=dto.role_id
        )
        validate_record(record, required_fields=('user_id', 'role_id'))
        return self._repository.update(record)

    def delete_user_roles(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
