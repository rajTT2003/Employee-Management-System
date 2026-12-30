from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.config.EarningTypes import EarningTypes

@dataclass(frozen=True)
class EarningTypesCreateDTO:
    company_id: int
    earning_name: str
    rate_multiplier: Decimal = Decimal('1.0000')
    is_taxable: bool = True
    is_active: bool = True

@dataclass(frozen=True)
class EarningTypesUpdateDTO:
    earning_type_id: int
    company_id: int
    earning_name: str
    rate_multiplier: Decimal
    is_taxable: bool
    is_active: bool

@dataclass(frozen=True)
class EarningTypesResponseDTO:
    earning_type_id: int
    company_id: int
    earning_name: str
    rate_multiplier: Decimal
    is_taxable: bool
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_earning_types(cls, earning_type: EarningTypes) -> 'EarningTypesResponseDTO':
        if earning_type.earning_type_id is None:
            raise ValueError('Cannot create a response DTO without an earning type ID')
        return cls(earning_type.earning_type_id, earning_type.company_id, earning_type.earning_name, earning_type.rate_multiplier, earning_type.is_taxable, earning_type.is_active, earning_type.created_at, earning_type.updated_at)
