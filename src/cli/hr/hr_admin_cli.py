from typing import Any

from src.cli.session import SessionManager


class HRAdminCLI:
    def __init__(self, session: SessionManager, handlers: dict[str, dict[str, Any]]):
        self._session = session
        self._handlers = handlers

    def _require_permission(self, permission: str) -> None:
        authorization = self._session.authorization
        if authorization is None:
            raise PermissionError('Authorization context is unavailable.')
        if not authorization.is_system_administrator and permission not in authorization.permissions:
            raise PermissionError(f'Missing permission: {permission}')

    def _handler(self, entity_name: str) -> Any:
        try:
            return self._handlers['hr'][entity_name]
        except KeyError:
            raise ValueError(f'{entity_name} handler is unavailable.')

    def create_employee(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('Employees').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create employee failed: {error}')

    def assign_employee(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('EmployeeAssignments').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Employee assignment failed: {error}')

    def set_compensation(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('EmployeeCompensations').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Compensation setup failed: {error}')

    def add_allowance(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('EmployeeAllowances').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Allowance setup failed: {error}')

    def add_deduction(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('EmployeeDeductions').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Deduction setup failed: {error}')

    def upload_document(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._handler('EmployeeDocuments').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Document setup failed: {error}')
