from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Countries:
    country_code: str
    country_name: str
    currency_code: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
