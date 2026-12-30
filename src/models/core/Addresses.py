from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Addresses:
    country_code: str
    street_address: str
    address_id: Optional[int] = None
    city: Optional[str] = None
    parish: Optional[str] = None
    postal_code: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
