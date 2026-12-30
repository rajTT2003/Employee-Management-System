from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.config.PayrollSettings import PayrollSettings

@dataclass(frozen=True)
class PayrollSettingsCreateDTO:
    company_id: int
    setting_name: str
    setting_value: Optional[str] = None

@dataclass(frozen=True)
class PayrollSettingsUpdateDTO:
    payroll_setting_id: int
    company_id: int
    setting_name: str
    setting_value: Optional[str]

@dataclass(frozen=True)
class PayrollSettingsResponseDTO:
    payroll_setting_id: int
    company_id: int
    setting_name: str
    setting_value: Optional[str]
    updated_at: Optional[datetime]
    created_at: Optional[datetime]

    @classmethod
    def from_payroll_settings(cls, setting: PayrollSettings) -> 'PayrollSettingsResponseDTO':
        if setting.payroll_setting_id is None:
            raise ValueError('Cannot create a response DTO without a payroll setting ID')
        return cls(setting.payroll_setting_id, setting.company_id, setting.setting_name, setting.setting_value, setting.updated_at, setting.created_at)
