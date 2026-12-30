from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class RefreshTokens:
    user_id: int
    token_hash: str
    expires_at: datetime
    refresh_token_id: Optional[int] = None
    revoked_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
