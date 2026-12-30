from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.CompanyBreakPolicy import CompanyBreakPolicy


@dataclass(frozen=True)
class CompanyBreakPolicyCreateDTO:
    company_id: int
    policy_name: str
    effective_from: date
    effective_to: Optional[date] = None
    is_active: bool = True


@dataclass(frozen=True)
class CompanyBreakPolicyUpdateDTO:
    break_policy_id: int
    company_id: int
    policy_name: str
    effective_from: date
    effective_to: Optional[date]
    is_active: Optional[bool]

@dataclass(frozen=True)
class CompanyBreakPolicyResponseDTO:
    break_policy_id: int
    company_id: int
    policy_name: str
    effective_from: date
    effective_to: Optional[date]
    is_active: Optional[bool]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_company_break_policy(cls, policy: CompanyBreakPolicy) -> 'CompanyBreakPolicyResponseDTO':
        if policy.break_policy_id is None:
            raise ValueError('Cannot create a response DTO without a break policy ID')

        return cls(
            break_policy_id=policy.break_policy_id,
            company_id=policy.company_id,
            policy_name=policy.policy_name,
            effective_from=policy.effective_from,
            effective_to=policy.effective_to,
            is_active=policy.is_active,
            created_at=policy.created_at,
            updated_at=policy.updated_at
        )
