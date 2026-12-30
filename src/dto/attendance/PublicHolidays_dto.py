from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.PublicHolidays import PublicHolidays


@dataclass(frozen=True)
class PublicHolidaysCreateDTO:
    country_code: str
    holiday_date: date
    holiday_name: str


@dataclass(frozen=True)
class PublicHolidaysUpdateDTO:
    holiday_id: int
    country_code: str
    holiday_date: date
    holiday_name: str

@dataclass(frozen=True)
class PublicHolidaysResponseDTO:
    holiday_id: int
    country_code: str
    holiday_date: date
    holiday_name: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_public_holidays(cls, holiday: PublicHolidays) -> 'PublicHolidaysResponseDTO':
        if holiday.holiday_id is None:
            raise ValueError('Cannot create a response DTO without a holiday ID')

        return cls(
            holiday_id=holiday.holiday_id,
            country_code=holiday.country_code,
            holiday_date=holiday.holiday_date,
            holiday_name=holiday.holiday_name,
            created_at=holiday.created_at,
            updated_at=holiday.updated_at
        )
