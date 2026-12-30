from typing import List, Optional

from src.services.validation import validate_record

from src.models.attendance.PublicHolidays import PublicHolidays
from src.repository.attendance.publicHolidays_repository import PublicHolidaysRepository
from src.dto.attendance.PublicHolidays_dto import (
    PublicHolidaysCreateDTO,
    PublicHolidaysUpdateDTO,
    PublicHolidaysResponseDTO
)


class PublicHolidaysService:
    def __init__(self, repository: PublicHolidaysRepository):
        self._repository = repository

    @staticmethod
    def _validate_publicholidays_data(dto: PublicHolidaysCreateDTO) -> PublicHolidays:
        record = PublicHolidays(
            country_code=dto.country_code,
            holiday_date=dto.holiday_date,
            holiday_name=dto.holiday_name
        )
        validate_record(record, required_fields=('country_code', 'holiday_date', 'holiday_name'), lengths={'country_code': 2, 'holiday_name': 150})
        return record

    def create_public_holidays(self, dto: PublicHolidaysCreateDTO) -> int:
        record = self._validate_publicholidays_data(dto)
        return self._repository.create(record)
    def get_public_holidays(self, record_id: int) -> Optional[PublicHolidaysResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PublicHolidaysResponseDTO.from_public_holidays(record)
    def get_all_public_holidays(self) -> List[PublicHolidaysResponseDTO]:
        return [PublicHolidaysResponseDTO.from_public_holidays(record) for record in self._repository.get_all()]
    def update_public_holidays(self, dto: PublicHolidaysUpdateDTO) -> bool:
        record = PublicHolidays(
            holiday_id=dto.holiday_id,
            country_code=dto.country_code,
            holiday_date=dto.holiday_date,
            holiday_name=dto.holiday_name
        )
        validate_record(record, required_fields=('country_code', 'holiday_date', 'holiday_name'), lengths={'country_code': 2, 'holiday_name': 150})
        return self._repository.update(record)

    def delete_public_holidays(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
