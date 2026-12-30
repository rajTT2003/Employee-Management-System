from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.RefreshTokens import RefreshTokens

@dataclass(frozen=True)
class RefreshTokensCreateDTO:
    user_id: int
    token_hash: str
    expires_at: datetime

@dataclass(frozen=True)
class RefreshTokensUpdateDTO:
    refresh_token_id: int
    revoked_at: Optional[datetime]

@dataclass(frozen=True)
class RefreshTokensResponseDTO:
    refresh_token_id: int
    user_id: int
    expires_at: datetime
    revoked_at: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_refresh_tokens(cls, token: RefreshTokens) -> 'RefreshTokensResponseDTO':
        if token.refresh_token_id is None:
            raise ValueError('Cannot create a response DTO without a refresh token ID')
        return cls(token.refresh_token_id, token.user_id, token.expires_at, token.revoked_at, token.created_at, token.updated_at)
