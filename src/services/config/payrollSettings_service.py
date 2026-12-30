from typing import List, Optional

from src.services.validation import validate_record

from src.models.config.PayrollSettings import PayrollSettings
from src.repository.config.payrollSettings_repository import PayrollSettingsRepository
from src.dto.config.PayrollSettings_dto import (
    PayrollSettingsCreateDTO,
    PayrollSettingsUpdateDTO,
    PayrollSettingsResponseDTO
)


class PayrollSettingsService:
    def __init__(self, repository: PayrollSettingsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payrollsettings_data(dto: PayrollSettingsCreateDTO) -> PayrollSettings:
        record = PayrollSettings(
            company_id=dto.company_id,
            setting_name=dto.setting_name,
            setting_value=dto.setting_value
        )
        validate_record(record, required_fields=('company_id', 'setting_name'), lengths={'setting_name': 100})
        return record

    def create_payroll_settings(self, dto: PayrollSettingsCreateDTO) -> int:
        record = self._validate_payrollsettings_data(dto)
        return self._repository.create(record)
    def get_payroll_settings(self, record_id: int) -> Optional[PayrollSettingsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayrollSettingsResponseDTO.from_payroll_settings(record)
    def get_all_payroll_settings(self) -> List[PayrollSettingsResponseDTO]:
        return [PayrollSettingsResponseDTO.from_payroll_settings(record) for record in self._repository.get_all()]
    def update_payroll_settings(self, dto: PayrollSettingsUpdateDTO) -> bool:
        record = PayrollSettings(
            payroll_setting_id=dto.payroll_setting_id,
            company_id=dto.company_id,
            setting_name=dto.setting_name,
            setting_value=dto.setting_value
        )
        validate_record(record, required_fields=('company_id', 'setting_name'), lengths={'setting_name': 100})
        return self._repository.update(record)

    def delete_payroll_settings(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
