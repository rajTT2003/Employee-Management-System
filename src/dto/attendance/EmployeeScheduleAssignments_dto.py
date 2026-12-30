from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.EmployeeScheduleAssignments import EmployeeScheduleAssignments


@dataclass(frozen=True)
class EmployeeScheduleAssignmentsCreateDTO:
    employee_id: int
    schedule_id: int
    effective_from: date
    effective_to: Optional[date] = None


@dataclass(frozen=True)
class EmployeeScheduleAssignmentsUpdateDTO:
    employee_schedule_assignment_id: int
    employee_id: int
    schedule_id: int
    effective_from: date
    effective_to: Optional[date]

@dataclass(frozen=True)
class EmployeeScheduleAssignmentsResponseDTO:
    employee_schedule_assignment_id: int
    employee_id: int
    schedule_id: int
    effective_from: date
    effective_to: Optional[date]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_schedule_assignments(cls, assignment: EmployeeScheduleAssignments) -> 'EmployeeScheduleAssignmentsResponseDTO':
        if assignment.employee_schedule_assignment_id is None:
            raise ValueError('Cannot create a response DTO without an employee schedule assignment ID')

        return cls(
            employee_schedule_assignment_id=assignment.employee_schedule_assignment_id,
            employee_id=assignment.employee_id,
            schedule_id=assignment.schedule_id,
            effective_from=assignment.effective_from,
            effective_to=assignment.effective_to,
            created_at=assignment.created_at,
            updated_at=assignment.updated_at
        )
