from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from src.models.attendance.CompanyBreakPolicyRules import CompanyBreakPolicyRules


@dataclass(frozen=True)
class CompanyBreakPolicyRulesCreateDTO:
    break_policy_id: int
    minimum_work_minutes: int
    break_minutes: int
    maximum_work_minutes: Optional[int] = None


@dataclass(frozen=True)
class CompanyBreakPolicyRulesUpdateDTO:
    break_policy_rule_id: int
    break_policy_id: int
    minimum_work_minutes: int
    maximum_work_minutes: Optional[int]
    break_minutes: int
    is_paid: bool

@dataclass(frozen=True)
class CompanyBreakPolicyRulesResponseDTO:
    break_policy_rule_id: int
    break_policy_id: int
    minimum_work_minutes: int
    maximum_work_minutes: Optional[int]
    break_minutes: int
    is_paid: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_company_break_policy_rules(cls, rule: CompanyBreakPolicyRules) -> 'CompanyBreakPolicyRulesResponseDTO':
        if rule.break_policy_rule_id is None:
            raise ValueError('Cannot create a response DTO without a break policy rule ID')

        return cls(
            break_policy_rule_id=rule.break_policy_rule_id,
            break_policy_id=rule.break_policy_id,
            minimum_work_minutes=rule.minimum_work_minutes,
            maximum_work_minutes=rule.maximum_work_minutes,
            break_minutes=rule.break_minutes,
            is_paid=rule.is_paid,
            created_at=rule.created_at,
            updated_at=rule.updated_at
        )
