from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.CompanyBreakPolicyRules import CompanyBreakPolicyRules
from src.repository.attendance.companyBreakPolicyRules_repository import CompanyBreakPolicyRulesRepository
from src.dto.attendance.CompanyBreakPolicyRules_dto import (
    CompanyBreakPolicyRulesCreateDTO,
    CompanyBreakPolicyRulesUpdateDTO,
    CompanyBreakPolicyRulesResponseDTO
)


class CompanyBreakPolicyRulesService:
    def __init__(self, repository: CompanyBreakPolicyRulesRepository):
        self._repository = repository

    @staticmethod
    def _validate_companybreakpolicyrules_data(dto: CompanyBreakPolicyRulesCreateDTO) -> CompanyBreakPolicyRules:
        record = CompanyBreakPolicyRules(
            break_policy_id=dto.break_policy_id,
            minimum_work_minutes=dto.minimum_work_minutes,
            break_minutes=dto.break_minutes,
            maximum_work_minutes=dto.maximum_work_minutes
        )
        validate_record(record, required_fields=('break_policy_id', 'minimum_work_minutes', 'break_minutes'), minimums={'break_minutes': 0.0, 'minimum_work_minutes': 0.0})
        return record

    def create_company_break_policy_rules(self, dto: CompanyBreakPolicyRulesCreateDTO) -> int:
        record = self._validate_companybreakpolicyrules_data(dto)
        return self._repository.create(record)
    def get_company_break_policy_rules(self, record_id: int) -> Optional[CompanyBreakPolicyRulesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return CompanyBreakPolicyRulesResponseDTO.from_company_break_policy_rules(record)
    def get_all_company_break_policy_rules(self) -> List[CompanyBreakPolicyRulesResponseDTO]:
        return [CompanyBreakPolicyRulesResponseDTO.from_company_break_policy_rules(record) for record in self._repository.get_all()]
    def update_company_break_policy_rules(self, dto: CompanyBreakPolicyRulesUpdateDTO) -> bool:
        record = CompanyBreakPolicyRules(
            break_policy_rule_id=dto.break_policy_rule_id,
            break_policy_id=dto.break_policy_id,
            minimum_work_minutes=dto.minimum_work_minutes,
            maximum_work_minutes=dto.maximum_work_minutes,
            break_minutes=dto.break_minutes,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('break_policy_id', 'minimum_work_minutes', 'break_minutes'), minimums={'break_minutes': 0.0, 'minimum_work_minutes': 0.0})
        return self._repository.update(record)

    def delete_company_break_policy_rules(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
