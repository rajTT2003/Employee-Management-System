from dataclasses import dataclass
from datetime import datetime, time
from typing import Optional

from src.models.attendance.WorkSchedules import WorkSchedules


@dataclass(frozen=True)
class WorkSchedulesCreateDTO:
    company_id: int
    schedule_name: str
    start_time: time
    end_time: time
    hours_per_day: float


@dataclass(frozen=True)
class WorkSchedulesUpdateDTO:
    schedule_id: int
    company_id: int
    schedule_name: str
    start_time: time
    end_time: time
    hours_per_day: float

@dataclass(frozen=True)
class WorkSchedulesResponseDTO:
    schedule_id: int
    company_id: int
    schedule_name: str
    start_time: time
    end_time: time
    hours_per_day: float
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_work_schedules(cls, schedule: WorkSchedules) -> 'WorkSchedulesResponseDTO':
        if schedule.schedule_id is None:
            raise ValueError('Cannot create a response DTO without a work schedule ID')

        return cls(
            schedule_id=schedule.schedule_id,
            company_id=schedule.company_id,
            schedule_name=schedule.schedule_name,
            start_time=schedule.start_time,
            end_time=schedule.end_time,
            hours_per_day=schedule.hours_per_day,
            created_at=schedule.created_at,
            updated_at=schedule.updated_at
        )
