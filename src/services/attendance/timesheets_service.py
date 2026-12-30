from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.Timesheets import Timesheets
from src.repository.attendance.timesheets_repository import TimesheetsRepository
from src.dto.attendance.Timesheets_dto import (
    TimesheetsCreateDTO,
    TimesheetsUpdateDTO,
    TimesheetsResponseDTO
)


class TimesheetsService:
    def __init__(self, repository: TimesheetsRepository):
        self._repository = repository

    @staticmethod
    def _validate_timesheets_data(dto: TimesheetsCreateDTO) -> Timesheets:
        record = Timesheets(
            employee_id=dto.employee_id,
            work_date=dto.work_date,
            earning_type_id=dto.earning_type_id,
            schedule_id=dto.schedule_id,
            clock_in=dto.clock_in,
            clock_out=dto.clock_out,
            break_minutes=dto.break_minutes,
            hours_worked=dto.hours_worked
        )
        validate_record(record, required_fields=('employee_id', 'work_date', 'break_minutes', 'hours_worked'), enums={'status': {'APPROVED', 'PENDING', 'REJECTED'}}, lengths={'status': 30}, minimums={'break_minutes': 0.0, 'hours_worked': 0.0})
        return record

    def create_timesheets(self, dto: TimesheetsCreateDTO) -> int:
        record = self._validate_timesheets_data(dto)
        return self._repository.create(record)

    def approve_timesheet(self, timesheet_id: int, approved_by: int) -> bool:
        timesheet = self._repository.get_by_id(timesheet_id)
        if timesheet is None:
            return False

        from datetime import datetime
        timesheet.status = 'APPROVED'
        timesheet.approved_by = approved_by
        timesheet.approved_at = datetime.utcnow()
        return self._repository.update(timesheet)

    def reject_timesheet(self, timesheet_id: int, approved_by: int) -> bool:
        timesheet = self._repository.get_by_id(timesheet_id)
        if timesheet is None:
            return False

        from datetime import datetime
        timesheet.status = 'REJECTED'
        timesheet.approved_by = approved_by
        timesheet.approved_at = datetime.utcnow()
        return self._repository.update(timesheet)
    def get_timesheets(self, record_id: int) -> Optional[TimesheetsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return TimesheetsResponseDTO.from_timesheets(record)
    def get_all_timesheets(self) -> List[TimesheetsResponseDTO]:
        return [TimesheetsResponseDTO.from_timesheets(record) for record in self._repository.get_all()]
    def update_timesheets(self, dto: TimesheetsUpdateDTO) -> bool:
        record = Timesheets(
            timesheet_id=dto.timesheet_id,
            employee_id=dto.employee_id,
            work_date=dto.work_date,
            earning_type_id=dto.earning_type_id,
            schedule_id=dto.schedule_id,
            clock_in=dto.clock_in,
            clock_out=dto.clock_out,
            break_minutes=dto.break_minutes,
            hours_worked=dto.hours_worked,
            status=dto.status,
            approved_by=dto.approved_by,
            approved_at=dto.approved_at
        )
        validate_record(record, required_fields=('employee_id', 'work_date', 'break_minutes', 'hours_worked'), enums={'status': {'APPROVED', 'PENDING', 'REJECTED'}}, lengths={'status': 30}, minimums={'break_minutes': 0.0, 'hours_worked': 0.0})
        return self._repository.update(record)

    def delete_timesheets(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
