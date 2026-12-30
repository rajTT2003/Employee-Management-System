from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.config.TaxBrackets import TaxBrackets

@dataclass(frozen=True)
class TaxBracketsCreateDTO:
    tax_rule_id: int
    lower_limit: Decimal
    rate_percent: Decimal
    upper_limit: Optional[Decimal] = None

@dataclass(frozen=True)
class TaxBracketsUpdateDTO:
    tax_bracket_id: int
    tax_rule_id: int
    lower_limit: Decimal
    upper_limit: Optional[Decimal]
    rate_percent: Decimal

@dataclass(frozen=True)
class TaxBracketsResponseDTO:
    tax_bracket_id: int
    tax_rule_id: int
    lower_limit: Decimal
    upper_limit: Optional[Decimal]
    rate_percent: Decimal
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_tax_brackets(cls, bracket: TaxBrackets) -> 'TaxBracketsResponseDTO':
        if bracket.tax_bracket_id is None:
            raise ValueError('Cannot create a response DTO without a tax bracket ID')
        return cls(bracket.tax_bracket_id, bracket.tax_rule_id, bracket.lower_limit, bracket.upper_limit, bracket.rate_percent, bracket.created_at, bracket.updated_at)
