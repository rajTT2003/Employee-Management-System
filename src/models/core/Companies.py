from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Companies:
    company_name: str
    company_id: Optional[int] = None
    registration_number: Optional[str] = None
    currency_code: str = 'JMD'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
