from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.core.Addresses import Addresses

@dataclass(frozen=True)
class AddressesCreateDTO:
    country_code: str
    street_address: str
    city: Optional[str] = None
    parish: Optional[str] = None
    postal_code: Optional[str] = None

@dataclass(frozen=True)
class AddressesUpdateDTO:
    address_id: int
    country_code: str
    street_address: str
    city: Optional[str]
    parish: Optional[str]
    postal_code: Optional[str]

@dataclass(frozen=True)
class AddressesResponseDTO:
    address_id: int
    country_code: str
    street_address: str
    city: Optional[str]
    parish: Optional[str]
    postal_code: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_addresses(cls, address: Addresses) -> 'AddressesResponseDTO':
        if address.address_id is None:
            raise ValueError('Cannot create a response DTO without an address ID')
        return cls(address.address_id, address.country_code, address.street_address, address.city, address.parish, address.postal_code, address.created_at, address.updated_at)
