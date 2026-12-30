from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.hr.Positions import Positions

@dataclass(frozen=True)
class PositionsCreateDTO:
    company_id: int
    position_name: str

@dataclass(frozen=True)
class PositionsUpdateDTO:
    position_id: int
    company_id: int
    position_name: str

@dataclass(frozen=True)
class PositionsResponseDTO:
    position_id: int
    company_id: int
    position_name: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_positions(cls, position: Positions) -> 'PositionsResponseDTO':
        if position.position_id is None:
            raise ValueError('Cannot create a response DTO without a position ID')
        return cls(position.position_id, position.company_id, position.position_name, position.created_at, position.updated_at)
