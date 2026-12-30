from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from src.models.attendance.LeaveTypes import LeaveTypes


@dataclass(frozen=True)
class LeaveTypesCreateDTO:
    company_id: int
    leave_name: str
    is_paid: bool = True


@dataclass(frozen=True)
class LeaveTypesUpdateDTO:
    leave_type_id: int
    company_id: int
    leave_name: str
    is_paid: bool

@dataclass(frozen=True)
class LeaveTypesResponseDTO:
    leave_type_id: int
    company_id: int
    leave_name: str
    is_paid: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_leave_types(cls, leave_type: LeaveTypes) -> 'LeaveTypesResponseDTO':
        if leave_type.leave_type_id is None:
            raise ValueError('Cannot create a response DTO without a leave type ID')

        return cls(
            leave_type_id=leave_type.leave_type_id,
            company_id=leave_type.company_id,
            leave_name=leave_type.leave_name,
            is_paid=leave_type.is_paid,
            created_at=leave_type.created_at,
            updated_at=leave_type.updated_at
        )
