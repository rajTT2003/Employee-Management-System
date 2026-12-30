from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class PublicHolidays:
    country_code: str
    holiday_date: date
    holiday_name: str
    holiday_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Holday: {self.holiday_name} on {self.holiday_date}'
