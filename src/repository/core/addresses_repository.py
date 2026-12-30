from typing import Any, List, Optional

from src.database.database import Database
from src.models.core.Addresses import Addresses
from src.repository.generic_repository import GenericRepository

class AddressesRepository(GenericRepository[Addresses, int]):
    def __init__(self, database: Database, connection: Any = None):
        super().__init__(database, connection)

    @staticmethod
    def _map_addresses(row) -> Addresses:
        return Addresses(
            address_id=row[0],
            country_code=row[1],
            street_address=row[2],
            city=row[3],
            parish=row[4],
            postal_code=row[5],
            created_at=row[6],
            updated_at=row[7]
        )

    def create(self, record: Addresses) -> int:
        sql = """
            INSERT INTO core.Addresses
            (
                CountryCode,
                StreetAddress,
                City,
                Parish,
                PostalCode
            )
            OUTPUT INSERTED.AddressId
            VALUES (?, ?, ?, ?, ?)
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.street_address,
                    record.city,
                    record.parish,
                    record.postal_code
                )
            )
            result = cursor.fetchone()
            if result is None:
                raise RuntimeError("Addresses creation did not return an ID.")
            return result[0]

    def get_by_id(self, address_id: int) -> Optional[Addresses]:
        sql = """
            SELECT
                AddressId,
                CountryCode,
                StreetAddress,
                City,
                Parish,
                PostalCode,
                CreatedAt,
                UpdatedAt
            FROM core.Addresses
            WHERE AddressId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (address_id,))
            row = cursor.fetchone()
            return self._map_addresses(row) if row else None

    def get_all(self) -> List[Addresses]:
        sql = """
            SELECT
                AddressId,
                CountryCode,
                StreetAddress,
                City,
                Parish,
                PostalCode,
                CreatedAt,
                UpdatedAt
            FROM core.Addresses
        """

        with self._cursor() as cursor:
            cursor.execute(sql)
            return [self._map_addresses(row) for row in cursor.fetchall()]

    def update(self, record: Addresses) -> bool:
        if record.address_id is None:
            raise ValueError("Cannot update Addresses without AddressId.")

        sql = """
            UPDATE core.Addresses
            SET
                CountryCode = ?,
                StreetAddress = ?,
                City = ?,
                Parish = ?,
                PostalCode = ?,
                UpdatedAt = SYSUTCDATETIME()
            WHERE AddressId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(
                sql,
                (
                    record.country_code,
                    record.street_address,
                    record.city,
                    record.parish,
                    record.postal_code,
                    record.address_id
                )
            )
            return cursor.rowcount > 0

    def delete(self, address_id: int) -> bool:
        sql = """
            DELETE FROM core.Addresses
            WHERE AddressId = ?
        """

        with self._cursor() as cursor:
            cursor.execute(sql, (address_id,))
            return cursor.rowcount > 0
