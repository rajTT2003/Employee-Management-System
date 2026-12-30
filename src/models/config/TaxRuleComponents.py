from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class TaxRuleComponents:
    tax_rule_id: int
    component_name: str
    calculation_type: str
    calculation_basis: str
    component_id: Optional[int] = None
    rate_percent: Optional[Decimal] = None
    annual_threshold: Optional[Decimal] = None
    annual_cap: Optional[Decimal] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
