from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.config.PayFrequencies import PayFrequencies

@dataclass(frozen=True)
class PayFrequenciesCreateDTO:
    frequency_name: str
    periods_per_year: int

@dataclass(frozen=True)
class PayFrequenciesUpdateDTO:
    pay_frequency_id: int
    frequency_name: str
    periods_per_year: int

@dataclass(frozen=True)
class PayFrequenciesResponseDTO:
    pay_frequency_id: int
    frequency_name: str
    periods_per_year: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_pay_frequencies(cls, frequency: PayFrequencies) -> 'PayFrequenciesResponseDTO':
        if frequency.pay_frequency_id is None:
            raise ValueError('Cannot create a response DTO without a pay frequency ID')
        return cls(frequency.pay_frequency_id, frequency.frequency_name, frequency.periods_per_year, frequency.created_at, frequency.updated_at)
