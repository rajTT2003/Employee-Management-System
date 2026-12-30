from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional
from src.models.config.TaxRules import TaxRules

@dataclass(frozen=True)
class TaxRulesCreateDTO:
    country_code: str
    tax_name: str
    tax_type: str
    effective_from: date
    effective_to: Optional[date] = None
    is_active: bool = True

@dataclass(frozen=True)
class TaxRulesUpdateDTO:
    tax_rule_id: int
    country_code: str
    tax_name: str
    tax_type: str
    effective_from: date
    effective_to: Optional[date]
    is_active: bool

@dataclass(frozen=True)
class TaxRulesResponseDTO:
    tax_rule_id: int
    country_code: str
    tax_name: str
    tax_type: str
    effective_from: date
    effective_to: Optional[date]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_tax_rules(cls, tax_rule: TaxRules) -> 'TaxRulesResponseDTO':
        if tax_rule.tax_rule_id is None:
            raise ValueError('Cannot create a response DTO without a tax rule ID')
        return cls(tax_rule.tax_rule_id, tax_rule.country_code, tax_rule.tax_name, tax_rule.tax_type, tax_rule.effective_from, tax_rule.effective_to, tax_rule.is_active, tax_rule.created_at, tax_rule.updated_at)
