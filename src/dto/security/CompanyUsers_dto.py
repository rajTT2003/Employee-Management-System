from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.CompanyUsers import CompanyUsers

@dataclass(frozen=True)
class CompanyUsersCreateDTO:
    company_id: int
    user_id: int
    employee_id: Optional[int] = None
    is_active: bool = True

@dataclass(frozen=True)
class CompanyUsersUpdateDTO:
    company_user_id: int
    company_id: int
    user_id: int
    employee_id: Optional[int]
    is_active: bool

@dataclass(frozen=True)
class CompanyUsersResponseDTO:
    company_user_id: int
    company_id: int
    user_id: int
    employee_id: Optional[int]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_company_users(cls, company_user: CompanyUsers) -> 'CompanyUsersResponseDTO':
        if company_user.company_user_id is None:
            raise ValueError('Cannot create a response DTO without a company user ID')
        return cls(company_user.company_user_id, company_user.company_id, company_user.user_id, company_user.employee_id, company_user.is_active, company_user.created_at, company_user.updated_at)
