from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.config.TaxRuleComponents import TaxRuleComponents

@dataclass(frozen=True)
class TaxRuleComponentsCreateDTO:
    tax_rule_id: int
    component_name: str
    calculation_type: str
    calculation_basis: str
    rate_percent: Optional[Decimal] = None
    annual_threshold: Optional[Decimal] = None
    annual_cap: Optional[Decimal] = None

@dataclass(frozen=True)
class TaxRuleComponentsUpdateDTO:
    component_id: int
    tax_rule_id: int
    component_name: str
    calculation_type: str
    calculation_basis: str
    rate_percent: Optional[Decimal]
    annual_threshold: Optional[Decimal]
    annual_cap: Optional[Decimal]

@dataclass(frozen=True)
class TaxRuleComponentsResponseDTO:
    component_id: int
    tax_rule_id: int
    component_name: str
    calculation_type: str
    calculation_basis: str
    rate_percent: Optional[Decimal]
    annual_threshold: Optional[Decimal]
    annual_cap: Optional[Decimal]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_tax_rule_components(cls, component: TaxRuleComponents) -> 'TaxRuleComponentsResponseDTO':
        if component.component_id is None:
            raise ValueError('Cannot create a response DTO without a tax rule component ID')
        return cls(component.component_id, component.tax_rule_id, component.component_name, component.calculation_type, component.calculation_basis, component.rate_percent, component.annual_threshold, component.annual_cap, component.created_at, component.updated_at)
