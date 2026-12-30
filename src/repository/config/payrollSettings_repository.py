from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.PayrollSettings import PayrollSettings
from src.repository.generic_repository import GenericRepository

class PayrollSettingsRepository(GenericRepository[PayrollSettings, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_payroll_settings(row) -> PayrollSettings:
        return PayrollSettings(
            payroll_setting_id=row[0],
            company_id=row[1],
            setting_name=row[2],
            setting_value=row[3],
            updated_at=row[4],
            created_at=row[5]
        )

    def create(self, record: PayrollSettings) -> int:
        sql = """
            INSERT INTO config.PayrollSettings
            (
                CompanyId,
                SettingName,
                SettingValue
            )
            OUTPUT INSERTED.PayrollSettingId
            VALUES (?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.setting_name,
                    record.setting_value
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("PayrollSettings creation did not return an ID.")
            return result[0]

    def get_by_id(self, payroll_setting_id: int) -> Optional[PayrollSettings]:
        sql = """
            SELECT
                PayrollSettingId,
                CompanyId,
                SettingName,
                SettingValue,
                UpdatedAt,
                CreatedAt
            FROM config.PayrollSettings
            WHERE PayrollSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payroll_setting_id,))
            row = cursor.fetchone()
            return self._map_payroll_settings(row) if row else None

    def get_all(self) -> List[PayrollSettings]:
        sql = """
            SELECT
                PayrollSettingId,
                CompanyId,
                SettingName,
                SettingValue,
                UpdatedAt,
                CreatedAt
            FROM config.PayrollSettings
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_payroll_settings(row) for row in cursor.fetchall()]

    def update(self, record: PayrollSettings) -> bool:
        if record.payroll_setting_id is None:
            raise ValueError("Cannot update PayrollSettings without PayrollSettingId.")

        sql = """
            UPDATE config.PayrollSettings
            SET
                CompanyId = ?,
                SettingName = ?,
                SettingValue = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE PayrollSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.company_id,
                    record.setting_name,
                    record.setting_value,
                    record.payroll_setting_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, payroll_setting_id: int) -> bool:
        sql = """
            DELETE FROM config.PayrollSettings
            WHERE PayrollSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (payroll_setting_id,))
            return cursor.rowcount > 0
