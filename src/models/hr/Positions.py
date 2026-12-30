from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Positions:
    company_id: int
    position_name: str
    position_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
