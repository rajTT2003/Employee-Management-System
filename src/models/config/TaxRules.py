from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class TaxRules:
    country_code: str
    tax_name: str
    tax_type: str
    effective_from: date
    tax_rule_id: Optional[int] = None
    effective_to: Optional[date] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
