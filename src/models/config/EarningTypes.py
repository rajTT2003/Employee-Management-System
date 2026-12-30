from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class EarningTypes:
    company_id: int
    earning_name: str
    earning_type_id: Optional[int] = None
    rate_multiplier: Decimal = Decimal('1.0000')
    is_taxable: bool = True
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
