from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.core.Companies import Companies

@dataclass(frozen=True)
class CompaniesCreateDTO:
    company_name: str
    registration_number: Optional[str] = None
    currency_code: str = 'JMD'

@dataclass(frozen=True)
class CompaniesUpdateDTO:
    company_id: int
    company_name: str
    registration_number: Optional[str]
    currency_code: str

@dataclass(frozen=True)
class CompaniesResponseDTO:
    company_id: int
    company_name: str
    registration_number: Optional[str]
    currency_code: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_companies(cls, company: Companies) -> 'CompaniesResponseDTO':
        if company.company_id is None:
            raise ValueError('Cannot create a response DTO without a company ID')
        return cls(company.company_id, company.company_name, company.registration_number, company.currency_code, company.created_at, company.updated_at)
