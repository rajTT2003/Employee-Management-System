from typing import List, Optional

from src.services.validation import validate_record

from src.models.security.RefreshTokens import RefreshTokens
from src.repository.security.refreshTokens_repository import RefreshTokensRepository
from src.dto.security.RefreshTokens_dto import (
    RefreshTokensCreateDTO,
    RefreshTokensUpdateDTO,
    RefreshTokensResponseDTO
)


class RefreshTokensService:
    def __init__(self, repository: RefreshTokensRepository):
        self._repository = repository

    @staticmethod
    def _validate_refreshtokens_data(dto: RefreshTokensCreateDTO) -> RefreshTokens:
        record = RefreshTokens(
            user_id=dto.user_id,
            token_hash=dto.token_hash,
            expires_at=dto.expires_at
        )
        validate_record(record, required_fields=('user_id', 'token_hash', 'expires_at'), lengths={'token_hash': 500})
        return record

    def create_refresh_tokens(self, dto: RefreshTokensCreateDTO) -> int:
        record = self._validate_refreshtokens_data(dto)
        return self._repository.create(record)
    def get_refresh_tokens(self, record_id: int) -> Optional[RefreshTokensResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return RefreshTokensResponseDTO.from_refresh_tokens(record)
    def get_all_refresh_tokens(self) -> List[RefreshTokensResponseDTO]:
        return [RefreshTokensResponseDTO.from_refresh_tokens(record) for record in self._repository.get_all()]
    def update_refresh_tokens(self, dto: RefreshTokensUpdateDTO) -> bool:
        record = RefreshTokens(
            refresh_token_id=dto.refresh_token_id,
            revoked_at=dto.revoked_at
        )
        validate_record(record, required_fields=('user_id', 'token_hash', 'expires_at'), lengths={'token_hash': 500})
        return self._repository.update(record)

    def delete_refresh_tokens(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
