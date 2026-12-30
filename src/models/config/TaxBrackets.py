from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class TaxBrackets:
    tax_rule_id: int
    lower_limit: Decimal
    rate_percent: Decimal
    upper_limit: Optional[Decimal] = None
    tax_bracket_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
