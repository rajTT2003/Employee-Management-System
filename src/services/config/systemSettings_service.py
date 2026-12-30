from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.SystemSettings import SystemSettings
from src.repository.config.systemSettings_repository import SystemSettingsRepository
from src.dto.config.SystemSettings_dto import (
    SystemSettingsCreateDTO,
    SystemSettingsUpdateDTO,
    SystemSettingsResponseDTO
)


class SystemSettingsService:
    def __init__(self, repository: SystemSettingsRepository):
        self._repository = repository

    @staticmethod
    def _validate_systemsettings_data(dto: SystemSettingsCreateDTO) -> SystemSettings:
        record = SystemSettings(
            setting_name=dto.setting_name,
            setting_value=dto.setting_value
        )
        validate_record(record, required_fields=('setting_name'), lengths={'setting_name': 100})
        return record

    def create_system_settings(self, dto: SystemSettingsCreateDTO) -> int:
        record = self._validate_systemsettings_data(dto)
        return self._repository.create(record)
    def get_system_settings(self, record_id: int) -> Optional[SystemSettingsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return SystemSettingsResponseDTO.from_system_settings(record)
    def get_all_system_settings(self) -> List[SystemSettingsResponseDTO]:
        return [SystemSettingsResponseDTO.from_system_settings(record) for record in self._repository.get_all()]
    def update_system_settings(self, dto: SystemSettingsUpdateDTO) -> bool:
        record = SystemSettings(
            system_setting_id=dto.system_setting_id,
            setting_name=dto.setting_name,
            setting_value=dto.setting_value
        )
        validate_record(record, required_fields=('setting_name'), lengths={'setting_name': 100})
        return self._repository.update(record)

    def delete_system_settings(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
