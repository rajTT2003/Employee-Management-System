from dataclasses import dataclass
from datetime import datetime, time
from typing import Optional

from src.models.attendance.WorkScheduleBreaks import WorkScheduleBreaks


@dataclass(frozen=True)
class WorkScheduleBreaksCreateDTO:
    schedule_id: int
    break_name: str
    break_start_time: time
    break_end_time: time
    break_minutes: int
    is_paid: bool = False


@dataclass(frozen=True)
class WorkScheduleBreaksUpdateDTO:
    schedule_break_id: int
    schedule_id: int
    break_name: str
    break_start_time: time
    break_end_time: time
    break_minutes: int
    is_paid: bool

@dataclass(frozen=True)
class WorkScheduleBreaksResponseDTO:
    schedule_break_id: int
    schedule_id: int
    break_name: str
    break_start_time: time
    break_end_time: time
    break_minutes: int
    is_paid: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_work_schedule_breaks(cls, schedule_break: WorkScheduleBreaks) -> 'WorkScheduleBreaksResponseDTO':
        if schedule_break.schedule_break_id is None:
            raise ValueError('Cannot create a response DTO without a schedule break ID')

        return cls(
            schedule_break_id=schedule_break.schedule_break_id,
            schedule_id=schedule_break.schedule_id,
            break_name=schedule_break.break_name,
            break_start_time=schedule_break.break_start_time,
            break_end_time=schedule_break.break_end_time,
            break_minutes=schedule_break.break_minutes,
            is_paid=schedule_break.is_paid,
            created_at=schedule_break.created_at,
            updated_at=schedule_break.updated_at
        )
