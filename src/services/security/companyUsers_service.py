from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.CompanyUsers import CompanyUsers
from src.repository.security.companyUsers_repository import CompanyUsersRepository
from src.dto.security.CompanyUsers_dto import (
    CompanyUsersCreateDTO,
    CompanyUsersUpdateDTO,
    CompanyUsersResponseDTO
)


class CompanyUsersService:
    def __init__(self, repository: CompanyUsersRepository):
        self._repository = repository

    @staticmethod
    def _validate_companyusers_data(dto: CompanyUsersCreateDTO) -> CompanyUsers:
        record = CompanyUsers(
            company_id=dto.company_id,
            user_id=dto.user_id,
            employee_id=dto.employee_id,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'user_id', 'is_active'))
        return record

    def create_company_users(self, dto: CompanyUsersCreateDTO) -> int:
        record = self._validate_companyusers_data(dto)
        return self._repository.create(record)
    def get_company_users(self, record_id: int) -> Optional[CompanyUsersResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return CompanyUsersResponseDTO.from_company_users(record)
    def get_all_company_users(self) -> List[CompanyUsersResponseDTO]:
        return [CompanyUsersResponseDTO.from_company_users(record) for record in self._repository.get_all()]
    def update_company_users(self, dto: CompanyUsersUpdateDTO) -> bool:
        record = CompanyUsers(
            company_user_id=dto.company_user_id,
            company_id=dto.company_id,
            user_id=dto.user_id,
            employee_id=dto.employee_id,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'user_id', 'is_active'))
        return self._repository.update(record)

    def delete_company_users(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
