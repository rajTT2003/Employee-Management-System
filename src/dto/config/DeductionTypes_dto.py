from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.config.DeductionTypes import DeductionTypes

@dataclass(frozen=True)
class DeductionTypesCreateDTO:
    company_id: int
    deduction_name: str
    calculation_type: str
    is_pre_tax: bool = False
    is_active: bool = True

@dataclass(frozen=True)
class DeductionTypesUpdateDTO:
    deduction_type_id: int
    company_id: int
    deduction_name: str
    calculation_type: str
    is_pre_tax: bool
    is_active: bool

@dataclass(frozen=True)
class DeductionTypesResponseDTO:
    deduction_type_id: int
    company_id: int
    deduction_name: str
    calculation_type: str
    is_pre_tax: bool
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_deduction_types(cls, deduction_type: DeductionTypes) -> 'DeductionTypesResponseDTO':
        if deduction_type.deduction_type_id is None:
            raise ValueError('Cannot create a response DTO without a deduction type ID')
        return cls(deduction_type.deduction_type_id, deduction_type.company_id, deduction_type.deduction_name, deduction_type.calculation_type, deduction_type.is_pre_tax, deduction_type.is_active, deduction_type.created_at, deduction_type.updated_at)
