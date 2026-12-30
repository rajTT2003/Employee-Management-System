from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class PayFrequencies:
    frequency_name: str
    periods_per_year: int
    pay_frequency_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
