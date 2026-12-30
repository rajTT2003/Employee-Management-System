import json
from pathlib import Path
from typing import Optional
from src.services.security.authorization_service import AuthorizationContext
from src.dto.security.Users_dto import UsersResponseDTO

class SessionManager:

    def __init__(self, session_file: str = '.session.json'):
        self._session_path = Path(session_file)
        self._current_user: Optional[UsersResponseDTO] = None
        self._company_id: Optional[int] = None
        self._company_name: Optional[str] = None
        self._authorization: Optional[AuthorizationContext] = None

    @property
    def current_user(self) -> Optional[UsersResponseDTO]:
        return self._current_user

    @property
    def is_authenticated(self) -> bool:
        return self._current_user is not None

    @property
    def company_id(self) -> Optional[int]:
        return self._company_id

    @property
    def company_name(self) -> Optional[str]:
        return self._company_name

    @property
    def authorization(self) -> Optional[AuthorizationContext]:
        return self._authorization

    def set_company(self, company_id: int, company_name: str) -> None:
        self._company_id = company_id
        self._company_name = company_name

    def set_authorization(self, authorization: AuthorizationContext) -> None:
        self._authorization = authorization

    def login(self, user: UsersResponseDTO, persist_to_disk: bool = True) -> None:
        self._current_user = user
        if persist_to_disk:
            data = {
                'user_id': user.user_id,
                'email': user.email,
                'is_active': user.is_active,
                'company_id': self._company_id,
                'company_name': self._company_name
            }
            self._session_path.write_text(json.dumps(data), encoding='utf-8')


    def restore_session(self) -> Optional[UsersResponseDTO]:
        if not self._session_path.exists():
            return None
        try:
            data = json.loads(self._session_path.read_text(encoding="utf-8"))
            self._current_user = UsersResponseDTO(
                user_id=data['user_id'],
                email=data['email'],
                is_active=data['is_active'],
                created_at=data.get('created_at'),
                updated_at=data.get('updated_at')
            )
            self._company_id = data.get('company_id')
            self._company_name = data.get('company_name')
            return self._current_user
        except Exception:
            self.logout()
            return None

    def logout(self) -> None:
        self._current_user = None
        self._company_id = None
        self._company_name = None
        self._authorization = None
        if self._session_path.exists():
            self._session_path.unlink()