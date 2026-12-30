from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.core.Countries import Countries

@dataclass(frozen=True)
class CountriesCreateDTO:
    country_code: str
    country_name: str
    currency_code: str

@dataclass(frozen=True)
class CountriesUpdateDTO:
    country_code: str
    country_name: str
    currency_code: str

@dataclass(frozen=True)
class CountriesResponseDTO:
    country_code: str
    country_name: str
    currency_code: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_countries(cls, country: Countries) -> 'CountriesResponseDTO':
        if not country.country_code:
            raise ValueError('Cannot create a response DTO without a country code')
        return cls(country.country_code, country.country_name, country.currency_code, country.created_at, country.updated_at)
