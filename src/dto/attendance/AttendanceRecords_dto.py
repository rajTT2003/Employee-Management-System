from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.AttendanceRecords import AttendanceRecords

@dataclass(frozen=True)
class AttendanceRecordsCreateDTO:
    employee_id: int
    attendance_date: date
    attendance_status: str
    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None

@dataclass(frozen=True)
class AttendanceRecordsUpdateDTO:
    attendance_id: int
    employee_id: Optional[int] = None
    attendance_date: Optional[date] = None
    attendance_status: Optional[str] = None
    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None



@dataclass(frozen=True)
class AttendanceRecordsResponseDTO:
    attendance_id: int
    employee_id: int
    attendance_date: date
    attendance_status: str
    clock_in: Optional[datetime]
    clock_out: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


    @classmethod
    def from_attendance_records(cls, attendanceRecords: AttendanceRecords) -> AttendanceRecordsResponseDTO:
        if attendanceRecords.attendance_id is None:
            raise ValueError('Cannot create a response DTO without an attendance records ID')

        return cls(
            attendance_id = attendanceRecords.attendance_id,
            employee_id = attendanceRecords.employee_id,
            attendance_date = attendanceRecords.attendance_date,
            attendance_status = attendanceRecords.attendance_status,
            clock_in = attendanceRecords.clock_in,
            clock_out = attendanceRecords.clock_out,
            created_at = attendanceRecords.created_at,
            updated_at = attendanceRecords.updated_at
        )