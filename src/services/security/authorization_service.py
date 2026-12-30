from dataclasses import dataclass

from src.repository.security.authorization_repository import AuthorizationRepository


@dataclass(frozen=True)
class AuthorizationContext:
    user_id: int
    roles: tuple[str, ...]
    permissions: tuple[str, ...]
    companies: tuple[tuple[int, str], ...]
    is_system_administrator: bool


class AuthorizationService:
    def __init__(self, repository: AuthorizationRepository):
        self._repository = repository

    def load(self, user_id: int) -> AuthorizationContext:
        memberships = self._repository.get_company_memberships(user_id)
        companies = tuple(
            (row[1], row[2])
            for row in memberships
            if bool(row[4])
        )
        return AuthorizationContext(
            user_id=user_id,
            roles=tuple(self._repository.get_user_roles(user_id)),
            permissions=tuple(self._repository.get_user_permissions(user_id)),
            companies=companies,
            is_system_administrator=self._repository.is_system_administrator(user_id)
        )

    def can_access_company(self, context: AuthorizationContext, company_id: int) -> bool:
        if context.is_system_administrator:
            return True
        return any(company_id == item[0] for item in context.companies)

    def has_permission(self, context: AuthorizationContext, permission: str) -> bool:
        if context.is_system_administrator:
            return True
        return permission in context.permissions
