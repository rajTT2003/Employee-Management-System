from typing import Any

import questionary

from src.cli.session import SessionManager


class CoreConfigCLI:
    def __init__(self, session: SessionManager, handlers: dict[str, dict[str, Any]]):
        self._session = session
        self._handlers = handlers

    def _require_permission(self, permission: str) -> None:
        authorization = self._session.authorization
        if authorization is None:
            raise PermissionError('Authorization context is unavailable.')
        if not authorization.is_system_administrator and permission not in authorization.permissions:
            raise PermissionError(f'Missing permission: {permission}')

    def _select_handler(self, schema: str, entity_name: str) -> Any:
        try:
            return self._handlers[schema][entity_name]
        except KeyError:
            raise ValueError(f'{entity_name} handler is unavailable.')

    def create_company(self) -> None:
        try:
            self._require_permission('settings.manage')
            handler = self._select_handler('core', 'Companies')
            handler.handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create company failed: {error}')

    def create_branch(self) -> None:
        try:
            self._require_permission('settings.manage')
            handler = self._select_handler('core', 'Branches')
            handler.handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create branch failed: {error}')

    def create_earning_type(self) -> None:
        try:
            self._require_permission('settings.manage')
            handler = self._select_handler('config', 'EarningTypes')
            handler.handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create earning type failed: {error}')

    def create_deduction_type(self) -> None:
        try:
            self._require_permission('settings.manage')
            handler = self._select_handler('config', 'DeductionTypes')
            handler.handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create deduction type failed: {error}')

    def create_tax_rule(self) -> None:
        try:
            self._require_permission('settings.manage')
            handler = self._select_handler('config', 'TaxRules')
            handler.handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Create tax rule failed: {error}')

    def manage_address(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('core', 'Addresses').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Address setup failed: {error}')

    def manage_country(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('core', 'Countries').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Country setup failed: {error}')

    def manage_department(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._select_handler('hr', 'Departments').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Department setup failed: {error}')

    def manage_position(self) -> None:
        try:
            self._require_permission('employees.manage')
            self._select_handler('hr', 'Positions').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Position setup failed: {error}')

    def manage_pay_frequency(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('config', 'PayFrequencies').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Pay frequency setup failed: {error}')

    def manage_payroll_setting(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('config', 'PayrollSettings').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Payroll setting failed: {error}')

    def manage_system_setting(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('config', 'SystemSettings').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'System setting failed: {error}')

    def manage_tax_bracket(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('config', 'TaxBrackets').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Tax bracket setup failed: {error}')

    def manage_tax_component(self) -> None:
        try:
            self._require_permission('settings.manage')
            self._select_handler('config', 'TaxRuleComponents').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Tax component setup failed: {error}')

    def manage_leave_type(self) -> None:
        try:
            self._require_permission('attendance.manage')
            self._select_handler('attendance', 'LeaveTypes').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Leave type setup failed: {error}')

    def manage_work_schedule(self) -> None:
        try:
            self._require_permission('attendance.manage')
            self._select_handler('attendance', 'WorkSchedules').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Work schedule setup failed: {error}')

    def manage_public_holiday(self) -> None:
        try:
            self._require_permission('attendance.manage')
            self._select_handler('attendance', 'PublicHolidays').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Public holiday setup failed: {error}')

    def manage_break_policy(self) -> None:
        try:
            self._require_permission('attendance.manage')
            self._select_handler('attendance', 'CompanyBreakPolicy').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Break policy setup failed: {error}')

    def manage_break_policy_rule(self) -> None:
        try:
            self._require_permission('attendance.manage')
            self._select_handler('attendance', 'CompanyBreakPolicyRules').handle_create()
        except (PermissionError, ValueError) as error:
            print(f'Break policy rule setup failed: {error}')
