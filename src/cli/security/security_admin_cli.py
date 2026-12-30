from typing import Any

import questionary

from src.cli.session import SessionManager
from src.dto.security.CompanyUsers_dto import CompanyUsersCreateDTO
from src.dto.security.UserRoles_dto import UserRolesCreateDTO
from src.services.security.companyUsers_service import CompanyUsersService
from src.services.security.userRoles_service import UserRolesService
from src.services.security.users_service import UsersService


class SecurityAdminCLI:
    def __init__(
        self,
        session: SessionManager,
        users_service: UsersService,
        company_users_service: CompanyUsersService,
        user_roles_service: UserRolesService
    ):
        self._session = session
        self._users_service = users_service
        self._company_users_service = company_users_service
        self._user_roles_service = user_roles_service

    def _require_permission(self, permission: str) -> None:
        authorization = self._session.authorization
        if authorization is None:
            raise PermissionError('Authorization context is unavailable.')
        if not authorization.is_system_administrator and permission not in authorization.permissions:
            raise PermissionError(f'Missing permission: {permission}')

    def create_user(self) -> None:
        try:
            self._require_permission('users.manage')
            email = questionary.text('Email:').ask()
            password = questionary.password('Temporary password:').ask()
            confirm = questionary.password('Confirm password:').ask()
            if password != confirm:
                raise ValueError('Passwords do not match.')
            user_id = self._users_service.register_user(email, password)
            print(f'User created: {user_id}')
        except (PermissionError, ValueError) as error:
            print(f'Create user failed: {error}')

    def deactivate_user(self) -> None:
        try:
            self._require_permission('users.manage')
            user_id = int(questionary.text('User ID:').ask())
            user = self._users_service.get_users(user_id)
            if user is None:
                raise ValueError('User not found.')
            result = self._users_service.set_active(user.user_id, False)
            print('User deactivated.' if result else 'User not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Deactivate user failed: {error}')

    def activate_user(self) -> None:
        try:
            self._require_permission('users.manage')
            user_id = int(questionary.text('User ID:').ask())
            result = self._users_service.set_active(user_id, True)
            print('User activated.' if result else 'User not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Activate user failed: {error}')

    def reset_password(self) -> None:
        try:
            self._require_permission('users.manage')
            user_id = int(questionary.text('User ID:').ask())
            password = questionary.password('New password:').ask()
            confirm = questionary.password('Confirm password:').ask()
            if password != confirm:
                raise ValueError('Passwords do not match.')
            result = self._users_service.reset_password(user_id, password)
            print('Password reset.' if result else 'User not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Reset password failed: {error}')

    def assign_role(self) -> None:
        try:
            self._require_permission('roles.manage')
            user_id = int(questionary.text('User ID:').ask())
            role_id = int(questionary.text('Role ID:').ask())
            result = self._user_roles_service.create_user_roles(
                UserRolesCreateDTO(user_id=user_id, role_id=role_id)
            )
            print(f'Role assigned. ID: {result}')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Assign role failed: {error}')

    def remove_role(self) -> None:
        try:
            self._require_permission('roles.manage')
            user_role_id = int(questionary.text('User Role ID:').ask())
            result = self._user_roles_service.delete_user_roles(user_role_id)
            print('Role removed.' if result else 'User-role mapping not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Remove role failed: {error}')

    def assign_company(self) -> None:
        try:
            self._require_permission('users.manage')
            user_id = int(questionary.text('User ID:').ask())
            company_id = int(questionary.text('Company ID:').ask())
            employee_id_text = questionary.text('Employee ID (optional):').ask()
            employee_id = int(employee_id_text) if employee_id_text else None
            result = self._company_users_service.create_company_users(
                CompanyUsersCreateDTO(
                    company_id=company_id,
                    user_id=user_id,
                    employee_id=employee_id,
                    is_active=True
                )
            )
            print(f'Company membership created. ID: {result}')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Assign company failed: {error}')

    def remove_company(self) -> None:
        try:
            self._require_permission('users.manage')
            company_user_id = int(questionary.text('Company User ID:').ask())
            result = self._company_users_service.delete_company_users(company_user_id)
            print('Company membership removed.' if result else 'Company membership not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Remove company failed: {error}')

    def link_employee(self) -> None:
        try:
            self._require_permission('users.manage')
            company_user_id = int(questionary.text('Company User ID:').ask())
            employee_id = int(questionary.text('Employee ID:').ask())
            membership = self._company_users_service.get_company_users(company_user_id)
            if membership is None:
                raise ValueError('Company membership not found.')

            from src.dto.security.CompanyUsers_dto import CompanyUsersUpdateDTO
            result = self._company_users_service.update_company_users(
                CompanyUsersUpdateDTO(
                    company_user_id=membership.company_user_id,
                    company_id=membership.company_id,
                    user_id=membership.user_id,
                    employee_id=employee_id,
                    is_active=membership.is_active
                )
            )
            print('Employee linked.' if result else 'Company membership not found.')
        except (PermissionError, TypeError, ValueError) as error:
            print(f'Link employee failed: {error}')
