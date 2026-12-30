from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class SystemSettings:
    setting_name: str
    system_setting_id: Optional[int] = None
    setting_value: Optional[str] = None
    updated_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
