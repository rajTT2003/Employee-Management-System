from typing import Any, List, Optional

from src.database.database import Database
from src.models.config.SystemSettings import SystemSettings
from src.repository.generic_repository import GenericRepository

class SystemSettingsRepository(GenericRepository[SystemSettings, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_system_settings(row) -> SystemSettings:
        return SystemSettings(
            system_setting_id=row[0],
            setting_name=row[1],
            setting_value=row[2],
            updated_at=row[3],
            created_at=row[4]
        )

    def create(self, record: SystemSettings) -> int:
        sql = """
            INSERT INTO config.SystemSettings
            (
                SettingName,
                SettingValue
            )
            OUTPUT INSERTED.SystemSettingId
            VALUES (?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.setting_name,
                    record.setting_value
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("SystemSettings creation did not return an ID.")
            return result[0]

    def get_by_id(self, system_setting_id: int) -> Optional[SystemSettings]:
        sql = """
            SELECT
                SystemSettingId,
                SettingName,
                SettingValue,
                UpdatedAt,
                CreatedAt
            FROM config.SystemSettings
            WHERE SystemSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (system_setting_id,))
            row = cursor.fetchone()
            return self._map_system_settings(row) if row else None

    def get_all(self) -> List[SystemSettings]:
        sql = """
            SELECT
                SystemSettingId,
                SettingName,
                SettingValue,
                UpdatedAt,
                CreatedAt
            FROM config.SystemSettings
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_system_settings(row) for row in cursor.fetchall()]

    def update(self, record: SystemSettings) -> bool:
        if record.system_setting_id is None:
            raise ValueError("Cannot update SystemSettings without SystemSettingId.")

        sql = """
            UPDATE config.SystemSettings
            SET
                SettingName = ?,
                SettingValue = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE SystemSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.setting_name,
                    record.setting_value,
                    record.system_setting_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, system_setting_id: int) -> bool:
        sql = """
            DELETE FROM config.SystemSettings
            WHERE SystemSettingId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (system_setting_id,))
            return cursor.rowcount > 0
