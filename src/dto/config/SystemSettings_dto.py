from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.config.SystemSettings import SystemSettings

@dataclass(frozen=True)
class SystemSettingsCreateDTO:
    setting_name: str
    setting_value: Optional[str] = None

@dataclass(frozen=True)
class SystemSettingsUpdateDTO:
    system_setting_id: int
    setting_name: str
    setting_value: Optional[str]

@dataclass(frozen=True)
class SystemSettingsResponseDTO:
    system_setting_id: int
    setting_name: str
    setting_value: Optional[str]
    updated_at: Optional[datetime]
    created_at: Optional[datetime]

    @classmethod
    def from_system_settings(cls, setting: SystemSettings) -> 'SystemSettingsResponseDTO':
        if setting.system_setting_id is None:
            raise ValueError('Cannot create a response DTO without a system setting ID')
        return cls(setting.system_setting_id, setting.setting_name, setting.setting_value, setting.updated_at, setting.created_at)
