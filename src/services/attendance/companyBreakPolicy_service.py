from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.CompanyBreakPolicy import CompanyBreakPolicy
from src.repository.attendance.companyBreakPolicy_repository import CompanyBreakPolicyRepository
from src.dto.attendance.CompanyBreakPolicy_dto import (
    CompanyBreakPolicyCreateDTO,
    CompanyBreakPolicyUpdateDTO,
    CompanyBreakPolicyResponseDTO
)


class CompanyBreakPolicyService:
    def __init__(self, repository: CompanyBreakPolicyRepository):
        self._repository = repository

    @staticmethod
    def _validate_companybreakpolicy_data(dto: CompanyBreakPolicyCreateDTO) -> CompanyBreakPolicy:
        record = CompanyBreakPolicy(
            company_id=dto.company_id,
            policy_name=dto.policy_name,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'policy_name', 'effective_from', 'is_active'), lengths={'policy_name': 100})
        return record

    def create_company_break_policy(self, dto: CompanyBreakPolicyCreateDTO) -> int:
        record = self._validate_companybreakpolicy_data(dto)
        return self._repository.create(record)
    def get_company_break_policy(self, record_id: int) -> Optional[CompanyBreakPolicyResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return CompanyBreakPolicyResponseDTO.from_company_break_policy(record)
    def get_all_company_break_policies(self) -> List[CompanyBreakPolicyResponseDTO]:
        return [CompanyBreakPolicyResponseDTO.from_company_break_policy(record) for record in self._repository.get_all()]
    def update_company_break_policy(self, dto: CompanyBreakPolicyUpdateDTO) -> bool:
        record = CompanyBreakPolicy(
            break_policy_id=dto.break_policy_id,
            company_id=dto.company_id,
            policy_name=dto.policy_name,
            effective_from=dto.effective_from,
            effective_to=dto.effective_to,
            is_active=dto.is_active
        )
        validate_record(record, required_fields=('company_id', 'policy_name', 'effective_from', 'is_active'), lengths={'policy_name': 100})
        return self._repository.update(record)

    def delete_company_break_policy(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
