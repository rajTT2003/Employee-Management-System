from datetime import datetime, date
from typing import Optional, List

from src.models.attendance.AttendanceRecords import AttendanceRecords
from src.repository.attendance.attendanceRecords_repository import AttendanceRecordsRepository
from src.dto.attendance.AttendanceRecords_dto import (
    AttendanceRecordsCreateDTO,
    AttendanceRecordsUpdateDTO,
    AttendanceRecordsResponseDTO
)
from src.services.validation import validate_record

VALID_STATUSES = {
    'PRESENT',
    'ABSENT',
    'LATE',
    'HALF_DAY',
    'HOLIDAY',
    'ON_LEAVE'
}


class AttendanceRecordsService:

    def __init__(self, repository: AttendanceRecordsRepository):
        self._repository = repository

    @staticmethod
    def _validate_attendance_records_data(
        employee_id: int,
        attendance_date: date,
        attendance_status: str,
        clock_in: Optional[datetime] = None,
        clock_out: Optional[datetime] = None
    ) -> AttendanceRecords:

        if not isinstance(attendance_status, str) or not attendance_status.strip():
            raise ValueError('Attendance status is required.')

        normalized_status = attendance_status.strip().upper()

        if clock_in is not None and clock_out is not None and clock_out < clock_in:
            raise ValueError('Clock-out time cannot be before clock-in time.')

        record = AttendanceRecords(
            employee_id=employee_id,
            attendance_date=attendance_date,
            attendance_status=normalized_status,
            clock_in=clock_in,
            clock_out=clock_out
        )

        validate_record(
            record,
            required_fields=('employee_id', 'attendance_date', 'attendance_status'),
            enums={'attendance_status': VALID_STATUSES},
            minimums={'employee_id': 1},
            date_orders=(('clock_in', 'clock_out'),)
        )

        return record

    def create_attendance_record(
        self,
        attendance_dto: AttendanceRecordsCreateDTO
    ) -> int:

        record = self._validate_attendance_records_data(
            employee_id=attendance_dto.employee_id,
            attendance_date=attendance_dto.attendance_date,
            attendance_status=attendance_dto.attendance_status,
            clock_in=attendance_dto.clock_in,
            clock_out=attendance_dto.clock_out
        )

        return self._repository.create(record)

    def get_attendance_record(
        self,
        attendance_id: int
    ) -> Optional[AttendanceRecordsResponseDTO]:

        if (
            not isinstance(attendance_id, int)
            or isinstance(attendance_id, bool)
            or attendance_id <= 0
        ):
            raise ValueError('Invalid attendance ID.')

        record = self._repository.get_by_id(attendance_id)

        if record is None:
            return None

        return AttendanceRecordsResponseDTO.from_attendance_records(record)

    def get_all_attendance_records(
        self
    ) -> List[AttendanceRecordsResponseDTO]:

        return [
            AttendanceRecordsResponseDTO.from_attendance_records(record)
            for record in self._repository.get_all()
        ]

    def update_attendance_record(
        self,
        attendance_dto: AttendanceRecordsUpdateDTO
    ) -> bool:

        if (
            not isinstance(attendance_dto.attendance_id, int)
            or isinstance(attendance_dto.attendance_id, bool)
            or attendance_dto.attendance_id <= 0
        ):
            raise ValueError('Invalid attendance ID.')

        record = self._validate_attendance_records_data(
            employee_id=attendance_dto.employee_id,
            attendance_date=attendance_dto.attendance_date,
            attendance_status=attendance_dto.attendance_status,
            clock_in=attendance_dto.clock_in,
            clock_out=attendance_dto.clock_out
        )

        record.attendance_id = attendance_dto.attendance_id

        return self._repository.update(record)

    def delete_attendance_record(
        self,
        attendance_id: int
    ) -> bool:

        if (
            not isinstance(attendance_id, int)
            or isinstance(attendance_id, bool)
            or attendance_id <= 0
        ):
            raise ValueError('Invalid attendance ID.')

        return self._repository.delete(attendance_id)
