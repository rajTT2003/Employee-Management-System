from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.WorkSchedules import WorkSchedules
from src.repository.attendance.workSchedules_repository import WorkSchedulesRepository
from src.dto.attendance.WorkSchedules_dto import (
    WorkSchedulesCreateDTO,
    WorkSchedulesUpdateDTO,
    WorkSchedulesResponseDTO
)


class WorkSchedulesService:
    def __init__(self, repository: WorkSchedulesRepository):
        self._repository = repository

    @staticmethod
    def _validate_workschedules_data(dto: WorkSchedulesCreateDTO) -> WorkSchedules:
        record = WorkSchedules(
            company_id=dto.company_id,
            schedule_name=dto.schedule_name,
            start_time=dto.start_time,
            end_time=dto.end_time,
            hours_per_day=dto.hours_per_day
        )
        validate_record(record, required_fields=('company_id', 'schedule_name', 'start_time', 'end_time', 'hours_per_day'), lengths={'schedule_name': 100}, minimums={'hours_per_day': 0.0})
        return record

    def create_work_schedules(self, dto: WorkSchedulesCreateDTO) -> int:
        record = self._validate_workschedules_data(dto)
        return self._repository.create(record)
    def get_work_schedules(self, record_id: int) -> Optional[WorkSchedulesResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return WorkSchedulesResponseDTO.from_work_schedules(record)
    def get_all_work_schedules(self) -> List[WorkSchedulesResponseDTO]:
        return [WorkSchedulesResponseDTO.from_work_schedules(record) for record in self._repository.get_all()]
    def update_work_schedules(self, dto: WorkSchedulesUpdateDTO) -> bool:
        record = WorkSchedules(
            schedule_id=dto.schedule_id,
            company_id=dto.company_id,
            schedule_name=dto.schedule_name,
            start_time=dto.start_time,
            end_time=dto.end_time,
            hours_per_day=dto.hours_per_day
        )
        validate_record(record, required_fields=('company_id', 'schedule_name', 'start_time', 'end_time', 'hours_per_day'), lengths={'schedule_name': 100}, minimums={'hours_per_day': 0.0})
        return self._repository.update(record)

    def delete_work_schedules(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
