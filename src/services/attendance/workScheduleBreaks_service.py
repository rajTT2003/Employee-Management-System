from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.WorkScheduleBreaks import WorkScheduleBreaks
from src.repository.attendance.workScheduleBreaks_repository import WorkScheduleBreaksRepository
from src.dto.attendance.WorkScheduleBreaks_dto import (
    WorkScheduleBreaksCreateDTO,
    WorkScheduleBreaksUpdateDTO,
    WorkScheduleBreaksResponseDTO
)


class WorkScheduleBreaksService:
    def __init__(self, repository: WorkScheduleBreaksRepository):
        self._repository = repository

    @staticmethod
    def _validate_workschedulebreaks_data(dto: WorkScheduleBreaksCreateDTO) -> WorkScheduleBreaks:
        record = WorkScheduleBreaks(
            schedule_id=dto.schedule_id,
            break_name=dto.break_name,
            break_start_time=dto.break_start_time,
            break_end_time=dto.break_end_time,
            break_minutes=dto.break_minutes,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('schedule_id', 'break_name', 'break_start_time', 'break_end_time', 'is_paid'), lengths={'break_name': 100})
        return record

    def create_work_schedule_breaks(self, dto: WorkScheduleBreaksCreateDTO) -> int:
        record = self._validate_workschedulebreaks_data(dto)
        return self._repository.create(record)
    def get_work_schedule_breaks(self, record_id: int) -> Optional[WorkScheduleBreaksResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return WorkScheduleBreaksResponseDTO.from_work_schedule_breaks(record)
    def get_all_work_schedule_breaks(self) -> List[WorkScheduleBreaksResponseDTO]:
        return [WorkScheduleBreaksResponseDTO.from_work_schedule_breaks(record) for record in self._repository.get_all()]
    def update_work_schedule_breaks(self, dto: WorkScheduleBreaksUpdateDTO) -> bool:
        record = WorkScheduleBreaks(
            schedule_break_id=dto.schedule_break_id,
            schedule_id=dto.schedule_id,
            break_name=dto.break_name,
            break_start_time=dto.break_start_time,
            break_end_time=dto.break_end_time,
            break_minutes=dto.break_minutes,
            is_paid=dto.is_paid
        )
        validate_record(record, required_fields=('schedule_id', 'break_name', 'break_start_time', 'break_end_time', 'is_paid'), lengths={'break_name': 100})
        return self._repository.update(record)

    def delete_work_schedule_breaks(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
